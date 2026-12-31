# xdocs MCP server

Running, deploying and developing the server behind `https://xdocs.dev/mcp`. For what it serves and how to connect, see the [root README](../README.md).

**Version:** 3.10.3 (`SERVER_VERSION` in `apple_docs_mcp.py`; CI labels the image with it). A release also changes the version in `server.json` (our entry in the official MCP registry) and in `../landing/.well-known/ai-catalog.json` (`https://xdocs.dev/.well-known/ai-catalog.json`, which directories read). Release notes are in [CHANGELOG.md](../CHANGELOG.md).

## Layout

One Docker image (`Dockerfile`) holds the docs and runs three programs under supervisord:

| Program | What it does | Log (`/data/logs/`) |
|---|---|---|
| Meilisearch 1.60.0 | Port 7700 inside the container (not published); database in `/data/meilisearch` | `meilisearch.log` |
| `scripts/startup_check.py` | Runs the indexer once on every start; not restarted if it fails | `startup-check.log` |
| `apple_docs_mcp.py` | The MCP server: Streamable HTTP, stateless, `/mcp`, `/health` and the private [usage page](#usage-page) on port 8000 | `mcp-server.log` |

Also here: `usage_stats.py`, `usage_text.py` and `stats_page/` (the usage page), `deploy.sh`, `docker-compose.yml` (production), `docker-compose.local.yml` (local build), `docker/` (`startup.sh`, `supervisord.conf`), `tests/`.

## Requirements

- Docker, or Python 3.14.5+ with [uv](https://docs.astral.sh/uv/) and Meilisearch 1.60.0
- Disk: about 16 GB (image ~3.2 GB, index ~6 GiB, and room for a second index during a rebuild)
- Memory: `docker-compose.yml` limits the container to 6 GB and 3 CPUs, `docker-compose.local.yml` to 3 GB

## Docker Deployment

`docker-compose.yml` runs `ghcr.io/averyy/apple-dev-docs:latest`, publishes the server on host port 8001 on `127.0.0.1` only and joins the external Docker network `web`, where the reverse proxy reaches it as `apple-docs-mcp:8000`.

```bash
git clone https://github.com/Averyy/apple-dev-docs.git
cd apple-dev-docs/mcp-server
cp ../.env.example .env       # compose reads mcp-server/.env
# In .env: set MEILI_MASTER_KEY (openssl rand -hex 32) and MEILI_SEARCH_KEY (the same key works),
# and add your hostname to ALLOWED_HOSTS
docker network create web     # once, if it doesn't exist
bash deploy.sh
```

The server is then at `http://localhost:8001/mcp`. The first start builds the index (~15-20 minutes); `/health` answers 503 `degraded` until it is done.

Update with `bash deploy.sh` too: a plain `docker compose up -d` never upgrades the database, and a newer Meilisearch won't open an older one's database. `deploy.sh`:

1. Pulls the image (`PULL=0` skips this, e.g. after `docker compose build`).
2. If the image's Meilisearch is newer than the database's `VERSION`: stops the container, copies the database to the volume `meilisearch_backup_<old version>` (needs its size + 2 GiB free, else stops nothing) and starts the new image with `MEILI_UPGRADE_DB=true`, which upgrades the database in place. An older engine is refused before anything changes.
3. Recreates the container (`docker compose up -d --remove-orphans --force-recreate`).
4. Waits up to `LIVE_TIMEOUT` seconds (900) for the container to serve: `/health` `healthy` or `indexing`, a Meilisearch search hit, no unfinished or failed upgrade task, and an answered `search_apple_docs` call. Otherwise it exits 1 and keeps the backup. A new database (no volume, `VERSION` or index yet) isn't waited for.
5. Deletes the backups once the container serves.

Rolling back to an older Meilisearch is done by hand from the backup: [CLAUDE.md](../CLAUDE.md), "Meilisearch volume".

**xdocs.dev:** `.github/workflows/docker-build.yml` builds the image on every push to `main` and on manual runs, baking in `BUILD_TIME`, `DOCS_UPDATED`, `DOC_FILE_COUNT` (the checkout's `.md` count) and a fresh copy of OpenAI's connector ranges. On the VPS it then copies `landing/` to `/var/www/xdocs/` and runs `deploy.sh`.

## Configuration

Docker's `ENV` and the compose `environment` override the Python defaults. The defaults below are the ones that apply.

| Variable | Default | Notes |
|---|---|---|
| `MEILI_MASTER_KEY` | none, required | Meilisearch's master key. The indexer uses it; the container won't start without it |
| `MEILI_SEARCH_KEY` | `MEILI_MASTER_KEY` | Key the server searches with. When unset or empty, the server uses the master key |
| `MCP_API_KEY` | none | Requests with `Authorization: Bearer <key>` skip the rate limit |
| `DASHBOARD_PASSWORD` | none | Password of the private [usage page](#usage-page) at `/mcp/stats`, user `admin`. Use a long random one (`openssl rand -hex 32`). Unset or blank: no page, and nothing is counted |
| `ALLOWED_HOSTS` | `xdocs.dev,www.xdocs.dev` | Host headers the server accepts, comma-separated. `localhost`, `127.0.0.1` and `[::1]` are always accepted; any other Host gets 421 |
| `RATE_LIMIT_REQUESTS` | 120 | POST requests per minute per IP address |
| `PLATFORM_RATE_LIMIT` | 1000 | Per minute, per address in the platform ranges below |
| `PLATFORM_CIDRS`¹ | `160.79.104.0/21,153.61.208.0/20` | Anthropic's connector ranges |
| `OPENAI_RANGES_FILE`¹ | `mcp-server/chatgpt-connectors.json` | OpenAI's ChatGPT connector ranges |
| `HTTP_PORT` | 8000 | Port in the container; the compose files map host 8001 to 8000 |
| `MEILI_HTTP_ADDR` | `http://localhost:7700` | Meilisearch URL. On localhost, replies are requested uncompressed |
| `MIN_EXPECTED_DOCS`¹ | 363000 | Fewest documents for `/health` to report `healthy` |
| `EXPECTED_FULL_INDEX_SIZE`¹ | 404000 | Denominator of `/health`'s `progress` |
| `MEILI_TIMEOUT`¹ | 10 | Meilisearch request timeout, seconds |
| `MEILI_MAX_RETRIES`¹ | 2 | Retries on connection errors and timeouts |
| `DOCUMENTATION_PATH` | Docker: `/data/documentation`; Python: the checkout's `documentation/` | Docs the server resolves page links against |
| `LOG_PATH`¹ | Docker: `/data/logs`; Python: `mcp-server/logs` | Folder of the usage page's `usage.db` |
| `MEILI_UPGRADE_DB` | `false` | Set to `true` only by `deploy.sh`, for an engine upgrade |
| `DOC_FILE_COUNT` | empty | Build argument (CI sets it). See [Indexing](#indexing) |

¹ `docker-compose.yml` doesn't pass these to the container: in Docker they keep their defaults unless you add them to its `environment`.

The proxy in front must send the client's address in `X-Forwarded-For`. The server trusts that header only from a private address and uses its last entry. Keep the port published on `127.0.0.1` only: on a public address callers skip the proxy, and over IPv6 docker-proxy hands the container a private address.

`MEILI_ADMIN_KEY` (in `docker-compose.yml` and `.env.example`) is not read by any code.

## Health

`GET /health` reads the live `apple-docs` index's stats on every call.

| Status | HTTP | Meaning |
|---|---|---|
| `healthy` | 200 | At least `MIN_EXPECTED_DOCS` documents, no recent index change |
| `indexing` | 503 | A document task on the live index is running or ended under 3.5 minutes ago. Adds `is_indexing` and `progress` |
| `degraded` | 503 | Fewer than `MIN_EXPECTED_DOCS` documents (also 0 when Meilisearch can't be reached) |

Other fields: `version`, `frameworks`, `documents`, `docs_updated` (last commit to `documentation/`), `last_indexed`, `last_index_full` (last rebuild swapped in), `image_built`. During a rebuild, `documents` stays the live index's count until the swap. The Docker healthcheck curls `/health` (Host: the first `ALLOWED_HOSTS` entry), so a 503 makes the container `unhealthy`.

## Usage page

`https://xdocs.dev/mcp/stats` (user `admin`, password `DASHBOARD_PASSWORD`) shows where the server lets people down, then how it is used: searches that found nothing or probably went wrong, pages we don't have, errors, slow calls and rate limit refusals, then calls, callers, apps, filters, popular words, releases and restarts. Today, yesterday, 7, 30 or 90 days, compared with the period before. Days are `America/New_York`.

- **The same numbers as JSON**, to hand to a script or an AI: `curl -u admin "https://xdocs.dev/mcp/stats/data?range=7"` (`today`, `yesterday`, `7`, `30`, `90`). `/mcp/stats/export` returns everything kept (from a day on with `?since=YYYY-MM-DD`), each search with the server version that answered it.
- **What is kept** is in one SQLite file, `/data/logs/usage.db`, on the `logs` volume, so it survives a deploy. Counts and the text of searches stay 190 days. No IP address is ever written. How it works and what counts as a problem: [CLAUDE.md](../CLAUDE.md), "Usage Page".
- **Ten wrong passwords** from one address lock that address out for 15 minutes.
- **If the file is damaged** the page says the saved counts can't be read. Delete `usage.db` and it starts again.

## Indexing

`scripts/index_to_meilisearch.py` keeps the `apple-docs` index in step with `documentation/`. In Docker it runs on every container start and logs its mode and reasons to `/data/logs/startup-check.log`. The live index serves every search throughout.

- **Update** (usual): adds new and changed files, and unchanged ones whose `imp`, `linked_by`, `ancestors` or inherited platforms changed (it reads them from the live index), then deletes the documents of removed files and leftover chunks. No changes, no index task.
- **Rebuild**: builds `apple-docs-build` and swaps it in atomically. Runs when there is no index yet, the hash file records another `PROCESSOR_VERSION` (7) or another index, an older indexer ran on the live index (a rollback), the live index is 6.5 days old or lacks an attribute the settings name, more than 25% of the files changed, or with `--force`.
- **Disk**: over a live index, a rebuild starts only with 1.2× the database's size on disk + 1 GiB free, and is stopped and deleted if free space falls under 1 GiB.
- **A due rebuild that fails or can't start**: the run updates the live index instead, records the rebuild as due and exits 1; the next start retries it.
- **Completeness**: when `DOC_FILE_COUNT` is set and the image holds another number of `.md` files, the run changes nothing and exits 1. Without it (local builds), the files must number at least 90% of the live index's documents. A rebuild is swapped in only with at least 90% as many documents as files.
- **Failures**: a failed Meilisearch task stops the run without saving hashes (exit 1), so the next run sends the same files. A file it can't index is skipped, logged and retried next run.
- Files over 50 KB are split into several documents; search returns one result per file.
- Hashes: `/data/logs/meilisearch_hashes.json` in Docker, `.hashes/meilisearch_hashes.json` locally.

Flags: `--force` (rebuild now), `--limit N` (first N files; rebuilds only a fresh index), `--dry-run`, `--docs-path` (default `../documentation`), `--index` (default `apple-docs`), `--batch-size` (default 10000), `--hash-file`, `--url`, `--api-key`.

## Local development

Without Docker (Python 3.14.5+):

```bash
uv venv --python 3.14 && source .venv/bin/activate
uv pip install -r requirements.txt -r mcp-server/requirements.txt
cp .env.example .env                  # set MEILI_MASTER_KEY; the server and the indexer read this file
docker run -d -p 7700:7700 -e MEILI_MASTER_KEY=<your key> -v meili-dev:/meili_data getmeili/meilisearch:v1.60.0
cd scripts && python index_to_meilisearch.py      # full build ~15-20 min; --limit 1000 for a quick one
cd ../mcp-server && python apple_docs_mcp.py      # http://localhost:8000/mcp
```

With Docker, building the image from the checkout (host architecture; the amd64 Meilisearch binary crashes under emulation on Apple Silicon):

```bash
cd mcp-server
docker compose -f docker-compose.local.yml up --build   # http://localhost:8001/mcp; MCP and Meilisearch keys: test123
docker compose -f docker-compose.local.yml down -v      # remove it and its volumes
```

That build has no `DOC_FILE_COUNT`. To build as CI does, pass it, then start without `--build`:

```bash
docker compose -f docker-compose.local.yml build --build-arg DOC_FILE_COUNT=$(find ../documentation -name '*.md' | wc -l | xargs)
docker compose -f docker-compose.local.yml up -d
```

## Updating the documentation

The scheduled workflow (`.github/workflows/scheduled-scrape.yml`, started Tuesday and Friday by cron on the VPS) runs these from the repo root, commits the changes and starts the image build. Scraping needs `uv pip install -r requirements.txt -r requirements-scrape.txt` and takes several hours.

```bash
python scripts/utilities/cleanup_removed_frameworks.py --yes   # remove frameworks Apple no longer lists
python scrape.py --all --yes --cleanup-orphans --auto-cleanup  # Apple frameworks and the DocC sites
python scripts/scrape_swift_docs.py                            # The Swift Programming Language
python scripts/scrape_hig_docs.py                              # Human Interface Guidelines
python scripts/scrape_mlx_docs.py                              # MLX, Core ML Tools, other Sphinx/GitHub docs, App Store pages
```

`scrape.py` also takes `--frameworks SwiftUI UIKit` or `--sites swift-org spi-carekit` (names in `scraper/site.py`) to scrape only some.

Removals are automatic:
- A framework missing from Apple's `technologies.json` on 2 consecutive runs is deleted.
- A page that answers 404/410, or that nothing links to any more, is deleted by `--cleanup-orphans --auto-cleanup`. A page whose fetch fails on 3 consecutive runs counts as removed.
- A framework's cleanup is skipped for the run when any of its requests fails with something other than 404/410, or its pages fail to save.
- If the orphans are at least half a framework's files or more than 1,000, they are deleted only when the next clean run finds them orphaned again.

## Tests

```bash
# Server unit tests (no Meilisearch needed)
cd mcp-server && python -m pytest -o addopts= --asyncio-mode=auto \
  tests/test_mcp_server_unit.py tests/test_health_endpoint.py tests/test_startup_check.py tests/test_usage_stats.py

# Indexer and scripts tests, from the repo root
PYTHONPATH=scripts:scripts/utilities python -m pytest -o addopts= --asyncio-mode=auto scripts/tests

# Scraper tests, from the repo root
python -m pytest -o addopts= --asyncio-mode=auto tests

# Type checks, from the repo root
mypy --ignore-missing-imports mcp-server/apple_docs_mcp.py
mypy --ignore-missing-imports mcp-server/scripts
```

Search quality, against a server with a complete index, from the repo root (it reads `documentation/` and `.hashes`). It scores `search_apple_docs` on `mcp-server/tests/golden_queries.json` by hit@3 and MRR, and `expand_result` symbol lookups by expand@1. Default server: `http://localhost:8001/mcp` with key `test123`, as `docker-compose.local.yml` serves it (`--url`, `--api-key` to change):

```bash
python scripts/tests/eval_search.py
python scripts/tests/eval_search.py --save /tmp/eval.json   # also records per-query results
```
