import ipaddress
import os
import re
from collections import deque
from collections.abc import Callable, Iterable, Iterator, Sequence
from itertools import chain
from pathlib import Path
from typing import Any

LOGS = {
    "server": "mcp-server.log",
    "indexer": "startup-check.log",
    "meilisearch": "meilisearch.log",
    "supervisor": "supervisord.log",
}
ROTATED = 5
LINES, MAX_LINES = 500, 5000
MAX_AROUND = 50
LINE_CHARS = 2000
BLOCK = 1_048_576

SECRET_NAME_RE = re.compile(r"KEY|PASSWORD|TOKEN|SECRET", re.I)
IPV6_RE = re.compile(r"(?<!\w)[0-9A-Fa-f:]*:[0-9A-Fa-f:.]*")
IPV4_RE = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?!\.?\d|\w)")


def mask(match: re.Match[str]) -> str:
    found = match[0]
    for end in range(len(found), max(len(found) - 4, 0), -1):
        try:
            ipaddress.ip_address(found[:end])
        except ValueError:
            continue
        return "[address]" + found[end:]
    return found


def cleaner(hidden: Iterable[str]) -> Callable[[str], str]:
    values = {*hidden, *(value for name, value in os.environ.items() if SECRET_NAME_RE.search(name))}
    secrets = sorted({value.strip() for value in values} - {""}, key=len, reverse=True)

    def clean(line: str) -> str:
        for secret in secrets:
            line = line.replace(secret, "[removed]")
        return IPV4_RE.sub(mask, IPV6_RE.sub(mask, line))

    return clean


def lines_backwards(path: Path) -> Iterator[str]:
    try:
        file = path.open("rb")
    except FileNotFoundError:
        return
    with file:
        end, rest = file.seek(0, os.SEEK_END), b""
        while end:
            start = max(0, end - BLOCK)
            file.seek(start)
            rest, *lines = (file.read(end - start) + rest).split(b"\n")
            yield from (line.decode("utf-8", "replace") for line in reversed(lines))
            end = start
        yield rest.decode("utf-8", "replace")


def read_log(folder: Path, log: str, words: Sequence[str], around: int, limit: int,
             hidden: Iterable[str]) -> dict[str, Any]:
    clean = cleaner(hidden)
    words = [word.casefold() for word in words if word]

    def wanted(line: str) -> bool:
        folded = line.casefold()
        return any(word in folded for word in words)

    files = [folder / LOGS[log], *(folder / f"{LOGS[log]}.{number}" for number in range(1, ROTATED + 1))]
    newest: list[str] = []
    newer: deque[str] = deque(maxlen=around)
    older = 0
    for line in chain.from_iterable(map(lines_backwards, files)):
        if not line.strip():
            continue
        if not words or wanted(line) and wanted(clean(line)):
            newest += [*newer, line]
            newer.clear()
            older = around
        elif older:
            newest.append(line)
            older -= 1
        else:
            newer.append(line)
        if len(newest) > limit:
            break
    return {"log": log, "more": len(newest) > limit,
            "lines": [clean(line)[:LINE_CHARS] for line in reversed(newest[:limit])]}
