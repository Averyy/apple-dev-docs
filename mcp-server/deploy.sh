#!/usr/bin/env bash
# Starts the image `docker compose pull` fetched. The deploy step of
# .github/workflows/docker-build.yml runs it on the VPS, in mcp-server/. Run it by hand there
# too (`bash deploy.sh`, or `PULL=0 bash deploy.sh` for an image already present): a plain
# `docker compose up -d` never upgrades the database.
#
# The database is the volume docker-compose.yml mounts at /data/meilisearch. When the image's
# Meilisearch is newer than the database's (its VERSION file), the deploy first copies the
# database to a labelled backup volume, with the container stopped, then starts the new image
# with MEILI_UPGRADE_DB=true (in the new container's environment until the next deploy
# recreates it), which upgrades the database in place. Every deploy then waits until the new
# container serves (/health, a search, a real MCP tool call, no upgrade task unfinished or
# failed) and fails if it doesn't, except on a new database (no volume, no VERSION, or no live
# index yet), whose index takes longer to build. Once it serves, the deploy deletes the backups,
# never the volume compose mounts nor one a container uses. If the copy
# fails, the old container starts again and nothing is upgraded. If the new container doesn't
# serve, the deploy fails and keeps the backup for a rollback by hand (CLAUDE.md, Meilisearch
# volume), until a later deploy finds the container serving with its upgrade succeeded. An
# image whose engine is older than the database's can't open it: that deploy is refused before
# anything is stopped (a rollback by hand points docker-compose.yml at another volume).
#
# Prints versions and sizes only.
set -euo pipefail

CONTAINER=${CONTAINER:-apple-docs-mcp}
DB_MOUNT=/data/meilisearch
BACKUP_LABEL=xdocs.meilisearch-backup
# Free space the copy must leave on the volume's filesystem
BACKUP_MARGIN_KB=${BACKUP_MARGIN_KB:-2097152}
# Seconds the new container gets to serve searches
LIVE_TIMEOUT=${LIVE_TIMEOUT:-900}
# 0 starts the image already present (local tests)
PULL=${PULL:-1}
RUNNING=false
VOLUME=""

# A closed SSH session (a cancelled run, a dropped connection) mustn't stop the script between
# stopping the old container and starting the new one: hangups are ignored, and so is a failed
# write of a log line
trap '' HUP PIPE
log() { echo "deploy: $*" 2>/dev/null || true; }
trap 'log "stopped: the command at line $LINENO failed"' ERR

# One deploy at a time (the workflow queues its runs too)
if command -v flock >/dev/null; then
    exec 9>"${TMPDIR:-/tmp}/xdocs-deploy.lock"
    flock -w 1800 9 || { log "another deploy is still running"; exit 1; }
fi

# Exits unless every argument is a whole number (a failed probe gives none)
numbers() {
    local n
    for n in "$@"; do
        case "$n" in ''|*[!0-9]*) log "couldn't measure the database's disk use: nothing was stopped or copied"; exit 1 ;; esac
    done
}

backups() { docker volume ls -q --filter "label=$BACKUP_LABEL"; }

# The backups this deploy may delete: not the volume compose mounts, nor one a container uses
# (a rollback by hand may run on a backup)
deletable_backups() {
    local backup
    for backup in $(backups); do
        [ "$backup" = "$VOLUME" ] && continue
        [ -n "$(docker ps -aq --filter "volume=$backup")" ] && continue
        echo "$backup"
    done
}

# The container this deploy stopped, started again
restart_old() {
    if [ "$RUNNING" = true ]; then
        docker start "$CONTAINER" >/dev/null 2>&1 || true
    fi
}

# KiB as GiB, one decimal
gib() { awk -v k="$1" 'BEGIN { printf "%.1f", k / 1048576 }'; }

# Whether the new container serves: /health answers healthy or indexing (a live index just
# updated), a search returns a hit, no upgrade task is unfinished or failed, after this
# deploy's upgrade its task succeeded, and the MCP server answers a real tool call.
# (Meilisearch writes the new VERSION as it starts, before the upgrade runs, so VERSION proves
# nothing.) CHECK names the check that didn't pass, for the log.
CHECK=""
serves() {
    local upgraded=$1 reply
    CHECK=health
    reply=$(docker exec "$CONTAINER" sh -c \
        'curl -s -m 5 -H "Host: ${ALLOWED_HOSTS%%,*}" "localhost:${HTTP_PORT:-8000}/health"' 2>/dev/null) || return 1
    case "$reply" in *'"status":"healthy"'*|*'"status":"indexing"'*) ;; *) return 1 ;; esac
    CHECK=search
    reply=$(docker exec "$CONTAINER" sh -c 'curl -s -m 10 -X POST -H "Authorization: Bearer $MEILI_MASTER_KEY" \
        -H "Content-Type: application/json" -d "{\"q\": \"URLSession\", \"limit\": 1}" \
        localhost:7700/indexes/apple-docs/search' 2>/dev/null) || return 1
    case "$reply" in *'"hits":[{'*) ;; *) return 1 ;; esac
    CHECK=upgrade-task
    reply=$(docker exec "$CONTAINER" sh -c 'curl -s -m 5 -H "Authorization: Bearer $MEILI_MASTER_KEY" \
        "localhost:7700/tasks?types=upgradeDatabase&statuses=enqueued,processing,failed&limit=1"' 2>/dev/null) || return 1
    case "$reply" in *'"results":[]'*) ;; *) return 1 ;; esac
    if [ "$upgraded" = true ]; then
        reply=$(docker exec "$CONTAINER" sh -c 'curl -s -m 5 -H "Authorization: Bearer $MEILI_MASTER_KEY" \
            "localhost:7700/tasks?types=upgradeDatabase&limit=1"' 2>/dev/null) || return 1
        case "$reply" in *'"status":"succeeded"'*) ;; *) return 1 ;; esac
    fi
    # The MCP server answers a real tool call (a 2026-07-28 search_apple_docs; with the API key
    # when one is set, which the rate limiter doesn't count). test_mcp_server_unit.py sends this
    # very call to the app (test_deploy_sh_tool_call_is_answered): keep them matched
    CHECK=mcp-call
    reply=$(docker exec "$CONTAINER" sh -c 'set --; [ -n "$MCP_API_KEY" ] && set -- -H "Authorization: Bearer $MCP_API_KEY"
        curl -s -m 20 -X POST -H "Host: ${ALLOWED_HOSTS%%,*}" -H "Content-Type: application/json" \
            -H "Accept: application/json, text/event-stream" -H "MCP-Protocol-Version: 2026-07-28" \
            -H "Mcp-Method: tools/call" -H "Mcp-Name: search_apple_docs" "$@" \
            -d "{\"jsonrpc\": \"2.0\", \"id\": 1, \"method\": \"tools/call\", \"params\": {\"name\": \"search_apple_docs\", \"arguments\": {\"query\": \"URLSession\", \"limit\": 1}, \"_meta\": {\"io.modelcontextprotocol/protocolVersion\": \"2026-07-28\", \"io.modelcontextprotocol/clientCapabilities\": {}, \"io.modelcontextprotocol/clientInfo\": {\"name\": \"deploy\", \"version\": \"1\"}}}}" \
            "localhost:${HTTP_PORT:-8000}/mcp"' 2>/dev/null) || return 1
    case "$reply" in *'Search Results'*) ;; *) return 1 ;; esac
    CHECK=""
}

if [ "$PULL" = 1 ]; then
    docker compose pull
fi
IMAGE=$(docker compose config --images 2>/dev/null | head -n 1 || true)
if [ -z "$IMAGE" ]; then
    IMAGE=$(sed -n 's/^ *image: *//p' docker-compose.yml | head -n 1)
fi
NEW=$(docker run --rm --entrypoint /usr/bin/meilisearch "$IMAGE" --version | awk '{print $2}')
if [ -z "$NEW" ]; then
    log "couldn't read the image's Meilisearch version: nothing was stopped"
    exit 1
fi
# The volume the new container mounts at DB_MOUNT, as compose names it (read with the image's
# Python); with a compose that can't print its config as JSON, the running container's
VOLUME=$( (docker compose config --format json 2>/dev/null || true) | docker run --rm -i --entrypoint python3 "$IMAGE" -c '
import json, sys
try:
    config = json.load(sys.stdin)
except ValueError:
    sys.exit()
for service in config["services"].values():
    for mount in service.get("volumes", []):
        if mount.get("type") == "volume" and mount.get("target") == sys.argv[1]:
            print(config["volumes"][mount["source"]]["name"])' "$DB_MOUNT")
if [ -z "$VOLUME" ]; then
    VOLUME=$(docker inspect -f "{{range .Mounts}}{{if eq .Destination \"$DB_MOUNT\"}}{{.Name}}{{end}}{{end}}" \
        "$CONTAINER" 2>/dev/null || true)
fi
RUNNING=$(docker inspect -f '{{.State.Running}}' "$CONTAINER" 2>/dev/null || echo false)
# A new database (no volume yet or no VERSION file; or, found once the new container answers, no
# live index yet: its first build still running) has nothing to back up, and the deploy doesn't
# wait for its index
OLD=""
NEWDB=false
# (a docker run on a missing volume would create it)
if [ -n "$VOLUME" ] && docker volume inspect "$VOLUME" >/dev/null 2>&1; then
    PROBE=$(docker run --rm --entrypoint sh -v "$VOLUME:/db:ro" "$IMAGE" \
        -c 'if [ -f /db/VERSION ]; then cat /db/VERSION; else echo none; fi' 2>/dev/null || true)
    case "$PROBE" in
        '') log "couldn't read the database's version on $VOLUME: nothing was stopped"; exit 1 ;;
        none) NEWDB=true ;;
        *) OLD=$PROBE ;;
    esac
else
    NEWDB=true
fi
log "image Meilisearch $NEW, database ${OLD:-none} (${VOLUME:-no volume yet})"

UPGRADE=false
if [ -n "$OLD" ] && [ "$OLD" != "$NEW" ]; then
    if [ "$(printf '%s\n%s\n' "$OLD" "$NEW" | sort -V | tail -n 1)" != "$NEW" ]; then
        log "the image's Meilisearch $NEW can't open the database's $OLD on $VOLUME: refused, nothing was stopped (a rollback points docker-compose.yml at another volume: CLAUDE.md, Meilisearch volume)"
        exit 1
    fi
    UPGRADE=true
fi

if [ "$UPGRADE" = true ]; then
    BACKUP="meilisearch_backup_$OLD"
    if [ "$BACKUP" = "$VOLUME" ]; then
        log "the database is on $VOLUME, a backup volume: copy it to a volume of its own first (CLAUDE.md, Meilisearch volume). Nothing was stopped"
        exit 1
    fi
    read -r USED_KB FREE_KB < <(docker run --rm --entrypoint sh -v "$VOLUME:/db:ro" "$IMAGE" \
        -c 'echo "$(du -sk /db | cut -f1) $(df -Pk /db | awk "NR == 2 {print \$4}")"')
    numbers "$USED_KB" "$FREE_KB"
    if [ "$FREE_KB" -lt $((USED_KB + BACKUP_MARGIN_KB)) ]; then
        log "not enough disk to back up the database before upgrading it: $(gib "$FREE_KB") GiB free, $(gib $((USED_KB + BACKUP_MARGIN_KB))) GiB needed. Nothing was stopped"
        exit 1
    fi
    # One left by an attempt that stopped before the upgrade: the database may have changed since
    if docker volume inspect "$BACKUP" >/dev/null 2>&1; then
        if [ -n "$(docker ps -aq --filter "volume=$BACKUP")" ]; then
            log "$BACKUP is in use by a container. Nothing was stopped"
            exit 1
        fi
        docker volume rm "$BACKUP" >/dev/null
    fi
    docker volume create --label "$BACKUP_LABEL=$OLD" "$BACKUP" >/dev/null
    log "Meilisearch $OLD -> $NEW: backing up $VOLUME ($(gib "$USED_KB") GiB) to $BACKUP, search down meanwhile"
    # From the stop to the new container's start, any exit starts the old container again
    trap restart_old EXIT
    if [ "$RUNNING" = true ]; then
        docker stop -t 30 "$CONTAINER" >/dev/null
    fi
    # GNU cp keeps each sparse 2 TiB data.mdb sparse (busybox cp would write it in full)
    if ! docker run --rm --entrypoint cp -v "$VOLUME:/from:ro" -v "$BACKUP:/to" "$IMAGE" \
            -a --sparse=always /from/. /to/; then
        log "the backup failed: starting the old container again, nothing upgraded"
        docker volume rm "$BACKUP" >/dev/null 2>&1 || true
        exit 1
    fi
    COPY_KB=$(docker run --rm --entrypoint sh -v "$BACKUP:/db:ro" "$IMAGE" -c 'du -sk /db | cut -f1' || true)
    if ! [[ "$COPY_KB" =~ ^[0-9]+$ ]] || [ "$COPY_KB" -lt $((USED_KB * 99 / 100)) ]; then
        log "the backup holds ${COPY_KB:-no} KiB of $USED_KB: starting the old container again, nothing upgraded"
        docker volume rm "$BACKUP" >/dev/null 2>&1 || true
        exit 1
    fi
    log "backed up ($(gib "$COPY_KB") GiB)"
fi

if ! MEILI_UPGRADE_DB=$UPGRADE docker compose up -d --remove-orphans --force-recreate; then
    trap - EXIT
    log "docker compose up failed; backups kept: $(backups | tr '\n' ' ')"
    exit 1
fi
trap - EXIT

# Every deploy waits until the new container serves, so a broken image fails the deploy. Not a
# new database: building the index from scratch takes longer than LIVE_TIMEOUT (/health answers
# 503 until it is renamed in); its backups, if any, are kept
if [ "$NEWDB" = true ]; then
    log "a new database (no live index yet): not waiting for its index to be built$( [ -n "$(backups)" ] && echo "; kept the backups $(backups | tr '\n' ' ')" || true)"
    exit 0
fi
log "waiting up to ${LIVE_TIMEOUT}s for the new container to serve"
deadline=$((SECONDS + LIVE_TIMEOUT))
until serves "$UPGRADE"; do
    # The volume this container mounts has no live index yet (404; 000 while Meilisearch starts)
    if [ "$(docker exec "$CONTAINER" sh -c \
            'curl -s -m 5 -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $MEILI_MASTER_KEY" localhost:7700/indexes/apple-docs' \
            2>/dev/null || true)" = 404 ]; then
        log "no live index yet (its first build is running): not waiting for it$( [ -n "$(backups)" ] && echo "; kept the backups $(backups | tr '\n' ' ')" || true)"
        exit 0
    fi
    if [ "$SECONDS" -ge "$deadline" ]; then
        if [ "$UPGRADE" = true ] || [ -n "$(backups)" ]; then
            log "the new container doesn't serve (failed check: $CHECK), or its database upgrade isn't done, after ${LIVE_TIMEOUT}s: deploy failed; kept the backups $(backups | tr '\n' ' ')for a rollback by hand"
        else
            log "the new container doesn't serve after ${LIVE_TIMEOUT}s (failed check: $CHECK): deploy failed"
        fi
        exit 1
    fi
    sleep 5
done
log "the new container serves searches (Meilisearch $NEW)"
for backup in $(deletable_backups); do
    if docker volume rm "$backup" >/dev/null 2>&1; then
        log "deleted the backup $backup"
    else
        log "couldn't delete the backup $backup"
    fi
done
