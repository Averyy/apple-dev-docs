import contextlib
import hashlib
import ipaddress
import json
import logging
import math
import re
import secrets
import sqlite3
import tempfile
import threading
import time
from base64 import b64encode
from collections import Counter, defaultdict, deque
from collections.abc import AsyncIterator, Callable, Iterable, Iterator, Mapping
from contextvars import ContextVar
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone, tzinfo
from pathlib import Path
from typing import Any, NamedTuple
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import anyio.to_thread
from starlette.applications import Starlette
from starlette.datastructures import QueryParams
from starlette.requests import Request
from starlette.responses import JSONResponse, PlainTextResponse, Response, StreamingResponse
from starlette.routing import Route

import log_reader
from usage_text import (
    FRAMEWORK_WORDS, PLATFORM_WORDS, about_page, named, same_question, scrub, shapes, words,
)

logger = logging.getLogger(__name__)

USER = "admin"
WRONG_PASSWORDS = 10
LOCK_SECONDS = 900
LOCKS = 10_000

KEEP_DAYS = 190
KEPT = (("texts", "day"), ("counts", "day"), ("starts", "at"))
TEXT_ROWS = 2000
EXPORT_ROWS = 1000
EXPORT_CHARS = 65_536
SHOWN_ROWS = 100
RANGES = {"today": (1, 0), "yesterday": (1, 1), "7": (7, 0), "30": (30, 0), "90": (90, 0)}
TREND_DAYS = 14

COUNT_SECONDS = 10
SAVE_SECONDS = 3600
MAX_CALLS = 2000
MAX_REFUSALS = 20_000
MAX_KEYS = 300
MAX_WORDS = 20_000
MAX_CALLERS = 100_000
MAX_FOLLOWED = 20

POPULAR_CALLERS = 10
OPEN_SECONDS = 300
RETRY_SECONDS = 120
THINKING_SECONDS = 1.0
LOW_RANK = 4
SLOW_MS = 1000
MS_STEP = 1.2

SEARCH, EXPAND = "search_apple_docs", "expand_result"
DEPLOY_CHECK = "deploy"
CALL_ARGUMENTS = ("query", "framework", "platform", "relevance_threshold", "file_path", "sections", "part")
PLATFORMS = frozenset({"ios", "ipados", "mac catalyst", "macos", "tvos", "visionos", "watchos"})
KNOWN_APPS = frozenset({
    "anthropic/claudeai", "antigravity-client", "claude-ai", "claude-code", "cline", "codex-mcp-client",
    "copilot", "cursor", "cursor-vscode", "gemini-cli-mcp-client", "mcp", "mcp-remote", "openai-mcp",
    "openai-mcp (responses api)", "opencode", "visual studio code", "windsurf", "zed"})
CALLER_MISTAKES = (
    ("Malformed call", "arguments\tnot an object"),
    ("Query cannot be empty", "query\tempty"),
    ("file_path is required", "file_path\tempty"),
    ("file_path is too long", "file_path\ttoo long"),
)
FAILURES = (
    ("Unable to connect to search backend", "The search engine didn't answer"),
    ("Search temporarily unavailable", "The search engine returned an error"),
    ("Unable to retrieve documentation", "The page couldn't be read"),
)
ARGUMENT_PROBLEMS = {"missing": "missing", "extra_forbidden": "not an argument", "string_too_long": "too long",
                     "too_long": "too long"}

NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,39}")
ARGUMENT_PROBLEM_RE = re.compile(r"^(\S.*)\n  .*\[type=(\w+)", re.M)
LINKED_RE = re.compile(r"-> expand_result: (\S+?\.md)")
AGENT_RE = re.compile(r"([^/\s(]+)(?:/v?(\d[\w.]*))?")
NOT_IN_APP_RE = re.compile(r"[^A-Za-z0-9 ._()/+-]")

SCHEMA = """
CREATE TABLE IF NOT EXISTS counts (day TEXT, hour INTEGER, kind TEXT, key TEXT, n INTEGER,
    PRIMARY KEY (day, kind, key, hour)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS texts (day TEXT, version TEXT, kind TEXT, tool TEXT, args TEXT, app TEXT, detail TEXT,
    times INTEGER, callers INTEGER, PRIMARY KEY (day, kind, version, tool, args, app, detail)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS starts (at TEXT PRIMARY KEY, version TEXT, build TEXT) WITHOUT ROWID;
"""
ADD_COUNT = "INSERT INTO counts VALUES (?, ?, ?, ?, ?) ON CONFLICT DO UPDATE SET n = n + excluded.n"
ADD_TEXT = f"""
INSERT INTO texts SELECT :day, :version, :kind, :tool, :args, :app, :detail, :times, :callers
WHERE (SELECT COUNT(*) FROM texts WHERE day = :day AND kind = :kind) < {TEXT_ROWS}
   OR EXISTS (SELECT 1 FROM texts WHERE day = :day AND kind = :kind AND version = :version AND tool = :tool AND args = :args
              AND app = :app AND detail = :detail)
ON CONFLICT DO UPDATE SET times = times + excluded.times, callers = callers + excluded.callers
"""

LISTS = f"""
WITH asked AS (
    SELECT version, kind, tool, args, SUM(times) AS times, SUM(callers) AS callers, MAX(day) AS day FROM texts
    WHERE day BETWEEN :first AND :last GROUP BY version, kind, tool, args),
ranked AS (
    SELECT *, COUNT(*) OVER (PARTITION BY kind) AS every, SUM(version = :version) OVER (PARTITION BY kind) AS now,
        ROW_NUMBER() OVER (PARTITION BY kind ORDER BY version = :version DESC, callers DESC, times DESC, day DESC) AS place
    FROM asked)
SELECT kind, every, now, version, tool, args, times, callers, day FROM ranked WHERE place <= {SHOWN_ROWS} ORDER BY kind, place
"""
MOMENTS = f"""
SELECT CASE WHEN kind = 'search' THEN 'wrong' WHEN kind != 'call' THEN kind
            WHEN key LIKE '%' || char(9) || 'invalid' THEN 'invalid'
            WHEN key = '{SEARCH}' || char(9) || 'nothing' THEN 'nothing' ELSE 'missing' END AS problem, day, hour, SUM(n)
FROM counts WHERE day BETWEEN ? AND ? AND (kind IN ('failed', 'refused')
    OR (kind = 'search' AND key IN ('low', 'off', 'again'))
    OR (kind = 'call' AND (key LIKE '%' || char(9) || 'invalid' OR key LIKE '%' || char(9) || 'nothing')))
GROUP BY problem, day, hour ORDER BY day, hour
"""

PAGE_FOLDER = Path(__file__).parent / "stats_page"
HEADERS = {
    "Cache-Control": "no-store",
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",
    "Cross-Origin-Resource-Policy": "same-origin",
    "Referrer-Policy": "no-referrer",
    "X-Content-Type-Options": "nosniff",
    "X-Robots-Tag": "noindex, nofollow",
}

_notes: ContextVar[dict[str, Any] | None] = ContextVar("usage_notes", default=None)


def note(**facts: Any) -> None:
    notes = _notes.get()
    if notes is not None:
        notes.update(facts)


def eastern() -> tzinfo:
    try:
        return ZoneInfo("America/New_York")
    except ZoneInfoNotFoundError:
        logger.warning("No time zone data: usage days are UTC")
        return timezone.utc


def network(address: str) -> str:
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        return address
    if isinstance(ip, ipaddress.IPv6Address):
        return str(ip.ipv4_mapped or ipaddress.IPv6Network((ip, 64), strict=False))
    return str(ip)


def clean_app(name: Any) -> str:
    return NOT_IN_APP_RE.sub("", name[:200])[:40].strip() if isinstance(name, str) else ""


def bounded(value: Any) -> Any:
    if isinstance(value, str):
        return value[:1024]
    if isinstance(value, list):
        return [str(item)[:64] for item in value[:20] if isinstance(item, str)]
    return value if isinstance(value, (int, float)) and abs(value) < 1e9 else None


def rank_label(rank: int) -> str:
    return str(rank) if rank < 4 else "4-5" if rank < 6 else "6-10" if rank <= 10 else "11+"


def docs_set(path: str) -> str:
    parts = path.removesuffix(".md").split("/")
    return parts[2] if len(parts) > 3 and parts[1] == "SPI" else parts[min(1, len(parts) - 1)]


def percentile(buckets: Mapping[int, int], share: float) -> int | None:
    left = share * sum(buckets.values())
    for bucket in sorted(buckets):
        left -= buckets[bucket]
        if left <= 0:
            return round(math.pow(MS_STEP, bucket + 0.5))
    return None


class Call(NamedTuple):
    at: float
    ms: float
    address: str
    platform: bool
    agent: str
    client: tuple[str, str]
    tool: str
    given: dict[str, Any]
    failed: bool
    reply: str
    notes: dict[str, Any]


class Refusal(NamedTuple):
    at: float
    kind: str
    address: str
    platform: bool


@dataclass
class Search:
    day: str
    hour: int
    at: float
    query: str
    framework: str
    platform: str
    traits: list[str]
    args: str
    app: str
    caller: bytes
    ranks: dict[str, int]
    linked: set[str]
    followed: bool
    best: int = 0
    page: str = ""
    again: str = ""

    def verdict(self) -> str:
        if not self.ranks:
            return "nothing"
        if not self.followed:
            return "hosted"
        if self.best:
            return "good" if self.best < LOW_RANK else "low"
        return "off" if self.page else "again" if self.again else "none"

    def detail(self) -> str:
        if self.best:
            return f"{self.verdict()}\t{self.best}\t{self.page}"
        return f"off\t{self.page}" if self.page else f"again\t{self.again}" if self.again else ""

    def retried_by(self, later: "Search", sent: float) -> bool:
        if self.best or self.page or self.again or self.args == later.args:
            return False
        if not THINKING_SECONDS <= sent - self.at <= RETRY_SECONDS:
            return False
        for names, one, other in ((FRAMEWORK_WORDS, self.framework, later.framework),
                                  (PLATFORM_WORDS, self.platform, later.platform)):
            before, after = named(self.query, names, one), named(later.query, names, other)
            if before and after and not before & after:
                return False
        top = next((path for path, rank in later.ranks.items() if rank == 1), "")
        return self.ranks.get(top, LOW_RANK) >= LOW_RANK and same_question(self.query, later.query)


class Word:
    __slots__ = ("times", "bad", "callers", "saved")

    def __init__(self) -> None:
        self.times = self.bad = 0
        self.callers: set[bytes] = set()
        self.saved = (0, 0)


class Usage:
    def __init__(self) -> None:
        self.clock: Callable[[], float] = time.time
        self.zone = eastern()
        self._reset()

    def _reset(self) -> None:
        self.on = False
        self.trouble = ""
        self._password = self._version = self._policy = ""
        self._page = b""
        self._path = Path()
        self._tools: frozenset[str] = frozenset()
        self._calls: deque[Call] = deque(maxlen=MAX_CALLS)
        self._refusals: deque[Refusal] = deque(maxlen=MAX_REFUSALS)
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._counts: Counter[tuple[str, int, str, str]] = Counter()
        self._texts: dict[tuple[str, str, str, str, str, str], list[int]] = {}
        self._held: Counter[tuple[str, str]] = Counter()
        self._starts: list[tuple[str, str, str]] = []
        self._tidied = ""
        self._new_day(self._local(self.clock()).date().isoformat())

    def _new_day(self, day: str) -> None:
        self._day = day
        self._salt = secrets.token_bytes(32)
        self._apps: dict[bytes, tuple[str, str]] = {}
        self._app_callers: defaultdict[str, set[bytes]] = defaultdict(set)
        self._seen: defaultdict[str, set[bytes]] = defaultdict(set)
        self._recent: dict[bytes, list[Search]] = {}
        self._keys: defaultdict[str, set[str]] = defaultdict(set)
        self._words: dict[str, Word] = {}
        self._wrong: dict[bytes, list[float]] = {}
        self._warned: set[str] = set()

    def attach(self, app: Starlette, server: Any, *, password: str, folder: str, version: str, build: str) -> None:
        self._reset()
        self._path = Path(folder) / "usage.db"
        self._password, self._version = password.strip(), version
        if not self._password:
            return
        try:
            self._load_page()
        except Exception as error:
            logger.error(f"Usage page is off: {type(error).__name__} reading {PAGE_FOLDER}")
            return
        self._starts.append((self._local(self.clock()).isoformat(timespec="seconds"), version, build))
        app.router.routes += [Route("/mcp/stats", self._show_page), Route("/mcp/stats/data", self._show_data),
                              Route("/mcp/stats/export", self._show_export),
                              Route("/mcp/stats/logs", self._show_logs)]
        inner = app.router.lifespan_context

        @contextlib.asynccontextmanager
        async def lifespan(running: Starlette) -> AsyncIterator[Any]:
            saver = threading.Thread(target=self._keep_saving, name="usage-stats", daemon=True)
            try:
                self._tools = frozenset(tool.name for tool in await server.list_tools())
                saver.start()
            except Exception as error:
                self.on = False
                self._lost(error)
            try:
                async with inner(running) as state:
                    yield state
            finally:
                if self.on:
                    self._stop.set()
                    await anyio.to_thread.run_sync(saver.join, 5)
                    await anyio.to_thread.run_sync(self.save, True)

        app.router.lifespan_context = lifespan
        self.on = True

    async def middleware(self, ctx: Any, call_next: Callable[[Any], Any]) -> Any:
        if not self.on or ctx.method not in ("initialize", "tools/call"):
            return await call_next(ctx)
        notes: dict[str, Any] = {}
        token = _notes.set(notes)
        started = time.perf_counter()
        result: Any = None
        try:
            result = await call_next(ctx)
        except Exception:
            self._put_call(ctx, None, notes, started)
            raise
        finally:
            _notes.reset(token)
        self._put_call(ctx, result, notes, started)
        return result

    def _put_call(self, ctx: Any, result: Any, notes: dict[str, Any], started: float) -> None:
        try:
            ms = (time.perf_counter() - started) * 1000
            params = ctx.params or {}
            meta = params.get("_meta")
            info = params.get("clientInfo") or (
                meta.get("io.modelcontextprotocol/clientInfo") if isinstance(meta, dict) else None)
            info = info if isinstance(info, dict) else {}
            given = params.get("arguments")
            given = given if isinstance(given, dict) else {}
            name = params.get("name")
            tool = "" if ctx.method == "initialize" else name[:200] if isinstance(name, str) else "unnamed"
            failed = result is None or bool(result.get("isError"))
            reply = "Malformed call"
            if result is not None:
                reply = result["content"][0]["text"] if tool and (failed or tool == SEARCH) else ""
            address, platform = ctx.request.state.caller
            self._calls.append(Call(
                self.clock(), ms, address, platform, ctx.request.headers.get("user-agent", "")[:200],
                (clean_app(info.get("name")), clean_app(info.get("version"))), tool,
                {name: bounded(given[name]) for name in (*CALL_ARGUMENTS, "offset", "summary_mode") if name in given},
                failed, reply[:20_000] if failed else reply, notes))
        except Exception as error:
            self._lost(error)

    def refused(self, address: str, platform: bool, kind: str = "refused") -> None:
        if self.on:
            self._refusals.append(Refusal(self.clock(), kind, address, platform))

    def _lost(self, error: Exception) -> None:
        name = type(error).__name__
        if name not in self._warned:
            self._warned.add(name)
            logger.warning(f"Usage counting failed ({name}); searches are not affected")

    def _keep_saving(self) -> None:
        saved = -math.inf
        while not self._stop.wait(COUNT_SECONDS):
            due = time.monotonic() - saved >= SAVE_SECONDS
            self.save(write=due)
            if due and not self.trouble:
                saved = time.monotonic()

    def save(self, ending: bool = False, write: bool = True) -> None:
        with self._lock:
            try:
                while self._calls:
                    self._take(self._take_call, self._calls.popleft())
                while self._refusals:
                    self._take(self._take_refusal, self._refusals.popleft())
                self._roll(self._local(self.clock()).date().isoformat())
                self._settle(math.inf if ending else self.clock() - OPEN_SECONDS)
                self._share_words()
                if write:
                    self._write()
                    self.trouble = ""
            except Exception as error:
                self.trouble = type(error).__name__
                self._lost(error)

    def _take(self, count: Callable[[Any], None], fact: Call | Refusal) -> None:
        try:
            self._roll(self._local(fact.at).date().isoformat())
            count(fact)
        except Exception as error:
            self._add("lost", type(error).__name__)
            self._lost(error)

    def _take_refusal(self, refusal: Refusal) -> None:
        moment = self._local(refusal.at)
        day = moment.date().isoformat()
        self._add(refusal.kind, "hosted" if refusal.platform else "direct", moment.hour, day)
        if self._first(refusal.kind, self._digest(network(refusal.address))):
            self._add(f"{refusal.kind}_callers", "", moment.hour, day)

    def _take_call(self, call: Call) -> None:
        app, version = self._app(call)
        if not call.tool or app == DEPLOY_CHECK:
            return
        app = self._capped("app name", app, KNOWN_APPS)
        hour = self._local(call.at).hour
        caller = b"hosted" if call.platform else self._digest(network(call.address))
        if len(self._app_callers[app]) < POPULAR_CALLERS:
            self._app_callers[app].add(caller)
        if call.platform:
            self._add("hosted", "")
        elif self._first("caller", caller):
            self._add("caller", "", hour)
        version = self._capped("app version", f"{app}\t{version}").rpartition("\t")[2]
        self._add("app", f"{app}\t{version}")

        outcome, label = self._outcome(call)
        if outcome == "unknown":
            name = call.tool if NAME_RE.fullmatch(call.tool) else "unnamed"
            self._add("call", "other\tinvalid", hour)
            self._add("invalid", self._capped("invalid", f"\t{name}\tno such tool"))
            return
        self._add("call", f"{call.tool}\t{outcome}", hour)
        if outcome == "invalid":
            for problem in label.split("\n"):
                self._add("invalid", self._capped("invalid", f"{call.tool}\t{problem}"))
            return
        args = self._arguments(call.given)
        if outcome == "failed":
            self._add("failed", f"{call.tool}\t{label}", hour)
            self._keep_text("failed", call.tool, args, app, label, caller)
            return
        self._add("ms", f"{call.tool}\t{int(math.log(max(call.ms, 1), MS_STEP))}")
        if call.ms >= SLOW_MS:
            self._add("slow", call.tool)
            self._keep_text("slow", call.tool, args, app, f"{round(call.ms / 1000)} s", caller)
        if call.tool == SEARCH:
            self._take_search(call, args, app, caller, hour, outcome)
        elif outcome == "nothing":
            self._keep_text("missing", call.tool, args, app, "", caller)
        elif call.tool == EXPAND and not call.platform:
            self._opened(caller + app.encode(), str(call.notes["opened"]), call.at)

    def _outcome(self, call: Call) -> tuple[str, str]:
        if call.tool not in self._tools:
            return "unknown", ""
        if not call.failed:
            found = {SEARCH: "ranks", EXPAND: "opened"}.get(call.tool)
            paging = call.tool == SEARCH and call.given.get("offset") not in (None, 0, "0")
            return ("nothing" if found and not call.notes.get(found) and not paging else "ok"), ""
        problems = [(name.split(".")[0], ARGUMENT_PROBLEMS.get(kind, "wrong type"))
                    for name, kind in ARGUMENT_PROBLEM_RE.findall(call.reply)[:20]]
        if problems:
            return "invalid", "\n".join(dict.fromkeys(
                f"{name if NAME_RE.fullmatch(name) else 'unnamed'}\t{problem}" for name, problem in problems))
        for text, label in CALLER_MISTAKES:
            if text in call.reply:
                return "invalid", label
        return "failed", next((label for text, label in FAILURES if text in call.reply), "Something broke")

    def _take_search(self, call: Call, args: str, app: str, caller: bytes, hour: int, outcome: str) -> None:
        ranks = dict(call.notes.get("ranks") or {})
        if not ranks and outcome != "nothing":
            return
        query, framework, platform = (str(call.given.get(name) or "").strip() for name in CALL_ARGUMENTS[:3])
        summary = str(call.given.get("summary_mode")).lower() in ("true", "1")
        traits = [f"mode\t{'summary' if summary else 'full'}", f"app\t{app}",
                  *(f"shape\t{shape}" for shape in shapes(query))]
        if framework:
            found = Counter(docs_set(path) for path in ranks).most_common(1)
            traits.append(f"framework\t{found[0][0] if found else ''}")
        if platform.lower() not in ("", "all"):
            traits.append(f"platform\t{platform.lower() if platform.lower() in PLATFORMS else ''}")
        search = Search(self._day, hour, call.at, query, framework, platform, traits, args, app, caller, ranks,
                        set(LINKED_RE.findall(call.reply)), not call.platform)
        if call.platform:
            self._finish(search)
            return
        recent = self._recent.setdefault(caller + app.encode(), [])
        for earlier in reversed(recent):
            if earlier.args == args and earlier.ranks and ranks:
                earlier.ranks = ranks | earlier.ranks
                earlier.linked |= search.linked
                earlier.at = call.at
                return
        for earlier in reversed(recent):
            if earlier.retried_by(search, call.at - call.ms / 1000):
                earlier.again = args
                break
        recent.append(search)
        if len(recent) > MAX_FOLLOWED:
            self._finish(recent.pop(0))

    def _opened(self, who: bytes, path: str, at: float) -> None:
        recent = [search for search in self._recent.get(who, []) if at - search.at <= OPEN_SECONDS]
        listed = [search for search in reversed(recent) if path in search.ranks]
        if listed:
            search = min(listed, key=lambda one: one.ranks[path])
            if not search.best or search.ranks[path] < search.best:
                search.best, search.page = search.ranks[path], path
        elif recent:
            search = recent[-1]
            if (not search.page and at - search.at <= RETRY_SECONDS and path not in search.linked
                    and about_page(search.query, path)):
                search.page = path

    def _settle(self, before: float) -> None:
        for who, searches in list(self._recent.items()):
            for search in searches:
                if search.at <= before:
                    self._finish(search)
            self._recent[who] = [search for search in searches if search.at > before]
            if not self._recent[who]:
                del self._recent[who]

    def _finish(self, search: Search) -> None:
        verdict = search.verdict()
        bad = verdict in ("nothing", "low", "off", "again")
        self._add("search", verdict, search.hour, search.day)
        if search.best:
            self._add("rank", rank_label(search.best), day=search.day)
        for trait in search.traits:
            self._add("trait", f"{trait}\t{verdict}", day=search.day)
        for word in words(search.query):
            if word not in self._words and len(self._words) >= MAX_WORDS:
                continue
            tally = self._words.setdefault(word, Word())
            tally.times += 1
            tally.bad += bad
            if len(tally.callers) < POPULAR_CALLERS:
                tally.callers.add(search.caller)
        kind = {"nothing": "nothing", "good": "good", "none": "unknown", "hosted": "unknown"}.get(verdict, "wrong")
        self._keep_text(kind, SEARCH, search.args, search.app, search.detail(), search.caller, search.day)

    def _share_words(self) -> None:
        for word, tally in self._words.items():
            if len(tally.callers) >= POPULAR_CALLERS and tally.saved != (tally.times, tally.bad):
                self._add("word", word, times=tally.times - tally.saved[0])
                self._add("bad_word", word, times=tally.bad - tally.saved[1])
                tally.saved = (tally.times, tally.bad)

    @staticmethod
    def _arguments(given: dict[str, Any]) -> str:
        kept: dict[str, Any] = {}
        for name in CALL_ARGUMENTS:
            value = given.get(name)
            if isinstance(value, str):
                value = scrub(value)
            elif isinstance(value, list):
                value = [scrub(item) for item in value]
            if value and not (name == "platform" and str(value).lower() == "all"):
                kept[name] = value
        return json.dumps(kept, ensure_ascii=False)

    def _app(self, call: Call) -> tuple[str, str]:
        link = self._digest(f"{call.address}\n{call.agent}")
        if call.client[0]:
            if link not in self._apps and len(self._apps) >= MAX_CALLERS:
                del self._apps[next(iter(self._apps))]
            self._apps[link] = call.client
        if link in self._apps:
            return self._apps[link]
        agent = AGENT_RE.match(call.agent)
        return (clean_app(agent[1]), clean_app(agent[2])) if agent else ("", "")

    def _digest(self, text: str) -> bytes:
        return hashlib.blake2b(text.encode("utf-8", "surrogatepass"), key=self._salt, digest_size=8).digest()

    def _first(self, kind: str, mark: bytes) -> bool:
        seen = self._seen[kind]
        if mark in seen or len(seen) >= MAX_CALLERS:
            return False
        seen.add(mark)
        return True

    def _capped(self, kind: str, key: str, known: frozenset[str] = frozenset()) -> str:
        keys = self._keys[kind]
        if key not in keys and len(keys) >= MAX_KEYS:
            return key.lower() if key.lower() in known else "\t".join(["other"] * (key.count("\t") + 1))
        keys.add(key)
        return key

    def _add(self, kind: str, key: str, hour: int = -1, day: str = "", times: int = 1) -> None:
        if times:
            self._counts[day or self._day, hour, kind, key] += times

    def _keep_text(self, kind: str, tool: str, args: str, app: str, detail: str, caller: bytes, day: str = "") -> None:
        if app and app.lower() not in KNOWN_APPS and len(self._app_callers[app]) < POPULAR_CALLERS:
            app = "Another app"
        row = (day or self._day, kind, tool, args, app, detail)
        if row not in self._texts and self._held[row[:2]] < TEXT_ROWS:
            self._held[row[:2]] += 1
            self._texts[row] = [0, 0]
        if row in self._texts:
            times = self._texts[row]
            times[0] += 1
            times[1] += self._first("text", self._digest(f"{kind}\n{tool}\n{args}") + caller)

    def _roll(self, day: str) -> None:
        if day > self._day:
            self._settle(math.inf)
            self._share_words()
            self._new_day(day)

    def _local(self, at: float) -> datetime:
        return datetime.fromtimestamp(at, self.zone)

    @contextlib.contextmanager
    def _database(self) -> Iterator[sqlite3.Connection]:
        if not self._path.exists():
            self._path.parent.mkdir(parents=True, exist_ok=True)
            self._path.touch(mode=0o600)
        db = sqlite3.connect(self._path, timeout=5)
        try:
            db.execute("PRAGMA secure_delete = ON")
            db.executescript(SCHEMA)
            with db:
                yield db
        finally:
            db.close()

    def _write(self) -> None:
        if not self._counts and not self._texts and not self._starts and self._tidied == self._day:
            return
        with self._database() as db:
            db.executemany(ADD_COUNT, [(*key, n) for key, n in self._counts.items()])
            db.executemany(ADD_TEXT, [
                dict(zip(("day", "kind", "tool", "args", "app", "detail"), row), version=self._version, times=times,
                     callers=callers)
                for row, (times, callers) in self._texts.items()])
            db.executemany("INSERT OR IGNORE INTO starts VALUES (?, ?, ?)", self._starts)
            self._delete_old(db)
        self._counts.clear()
        self._texts.clear()
        self._held.clear()
        self._starts.clear()
        self._tidied = self._day

    def _delete_old(self, db: sqlite3.Connection) -> None:
        oldest = (date.fromisoformat(self._day) - timedelta(KEEP_DAYS)).isoformat()
        for table, column in KEPT:
            db.execute(f"DELETE FROM {table} WHERE {column} <= ?", [oldest])

    def report(self, days: int, back: int = 0) -> dict[str, Any]:
        self.save()
        now = self._local(self.clock())
        last = now.date() - timedelta(back)
        hour, part = (24, 0.0) if back else (now.hour, now.minute / 60)
        first = last - timedelta(days - 1)
        span = (first.isoformat(), last.isoformat())
        before = ((first - timedelta(days)).isoformat(), (last - timedelta(days)).isoformat())
        with self._database() as db:
            since = db.execute("SELECT MIN(day) FROM counts").fetchone()[0]
            starts = db.execute("SELECT at, version, build FROM starts ORDER BY at").fetchall()
            current = self._totals(db.execute(
                "SELECT kind, key, SUM(n) FROM counts WHERE day BETWEEN ? AND ? GROUP BY kind, key", span))
            earlier = self._totals(db.execute(
                "SELECT kind, key, SUM(CASE WHEN day < ? OR hour < ? THEN n WHEN hour = ? THEN n * ? ELSE 0 END) "
                "FROM counts WHERE day BETWEEN ? AND ? GROUP BY kind, key",
                (before[1], hour, hour, part, *before)))
            daily = db.execute(
                "SELECT day, kind, key, SUM(n) FROM counts WHERE day BETWEEN ? AND ? AND hour >= 0 "
                "GROUP BY day, kind, key", (min(first, last - timedelta(TREND_DAYS - 1)).isoformat(), span[1])).fetchall()
            hourly = db.execute(
                "SELECT day, hour, SUM(n) FROM counts WHERE day BETWEEN ? AND ? AND kind = 'call' GROUP BY day, hour",
                span).fetchall()
            moments = db.execute(MOMENTS, span).fetchall()
            lists = self._lists(db, first, last)
        return {
            "now": now.isoformat(timespec="seconds"), "first": span[0], "last": span[1], "since": since,
            "compared": since is not None and since < before[0], "version": self._version, "trouble": self.trouble,
            "waiting": sum(len(searches) for searches in self._recent.copy().values()),
            "current": current, "before": earlier, "daily": daily, "hourly": hourly, "moments": moments,
            "starts": starts, **lists,
        }

    @staticmethod
    def _totals(rows: Iterable[tuple[str, str, float]]) -> dict[str, Any]:
        totals: defaultdict[str, dict[str, Any]] = defaultdict(dict)
        speeds: defaultdict[str, dict[int, int]] = defaultdict(dict)
        for kind, key, n in rows:
            if kind == "ms":
                tool, bucket = key.split("\t")
                speeds[tool][int(bucket)] = round(n)
            else:
                totals[kind][key] = round(n)
        totals["speed"] = {tool: [percentile(buckets, 0.5), percentile(buckets, 0.95)]
                           for tool, buckets in speeds.items()}
        return totals

    def export(self, since: str) -> Iterator[str]:
        self.save()
        file = tempfile.TemporaryFile("w+", encoding="utf-8")
        file.writelines(self._export_parts(since))
        file.seek(0)
        return iter(lambda: file.read(EXPORT_CHARS), "")

    def _export_parts(self, since: str) -> Iterator[str]:
        head = {"now": self._local(self.clock()).isoformat(timespec="seconds"), "version": self._version}
        text = json.dumps(head)[:-1]
        with self._database() as db:
            for table, column in KEPT:
                rows = db.execute(f"SELECT * FROM {table} WHERE {column} >= ?", [since])
                text += f', "{table}": ['
                comma = ""
                while batch := rows.fetchmany(EXPORT_ROWS):
                    yield text + comma + json.dumps(batch)[1:-1]
                    text, comma = "", ", "
                text += "]"
        yield text + "}"

    def _lists(self, db: sqlite3.Connection, first: date, last: date) -> dict[str, Any]:
        days = [(first + timedelta(day)).isoformat() for day in range((last - first).days + 1)]
        lists: dict[str, dict[str, Any]] = {kind: {"all": 0, "now": 0, "rows": []} for kind in (
            "nothing", "wrong", "good", "unknown", "missing", "failed", "slow")}
        said: Counter[str] = Counter()
        for kind, every, now, version, tool, args, times, callers, day in db.execute(
                LISTS, {"first": days[0], "last": days[-1], "version": self._version}).fetchall():
            apps: Counter[str] = Counter()
            details: Counter[str] = Counter()
            for app, detail, n in db.execute(
                    "SELECT app, detail, SUM(times) FROM texts WHERE kind = ? AND version = ? AND tool = ? AND args = ? "
                    f"AND day IN ({', '.join('?' * len(days))}) GROUP BY app, detail", (kind, version, tool, args, *days)):
                apps[app] += n
                details[detail] += n
            asked = json.loads(args)
            lists[kind].update(all=every, now=now)
            lists[kind]["rows"].append({"version": version, "tool": tool, "args": asked, "times": times,
                                        "callers": callers, "day": day, "apps": apps, "details": details})
            if kind in ("nothing", "wrong"):
                for word in set(words(str(asked.get("query", "")))):
                    said[word] += callers
        return {"lists": lists, "said": [item for item in said.most_common(20) if item[1] > 1]}

    def _load_page(self) -> None:
        page = re.sub(r"\{\{([\w.-]+)\}\}", lambda match: b64encode((PAGE_FOLDER / match[1]).read_bytes()).decode(),
                      (PAGE_FOLDER / "stats.html").read_text(encoding="utf-8"))

        def hashes(tag: str) -> str:
            return " ".join(f"'sha256-{b64encode(hashlib.sha256(block.encode()).digest()).decode()}'"
                            for block in re.findall(rf"<{tag}>(.*?)</{tag}>", page, re.S))

        self._page = page.encode()
        self._policy = (f"default-src 'none'; script-src {hashes('script')}; style-src {hashes('style')}; "
                        "img-src data:; font-src data:; connect-src 'self'; base-uri 'none'; form-action 'none'; "
                        "frame-ancestors 'none'")

    def _sign_in(self) -> bytes:
        return b64encode(f"{USER}:{self._password}".encode())

    def _locked_out(self, request: Request) -> Response | None:
        address = request.state.caller[0]
        who, now = self._digest("password\n" + network(address)), self.clock()
        tries = [at for at in self._wrong.get(who, []) if now - at < LOCK_SECONDS]
        if len(tries) >= WRONG_PASSWORDS:
            return PlainTextResponse("Too many wrong passwords. Try again later.", 429, {
                **HEADERS, "Retry-After": str(math.ceil(tries[0] + LOCK_SECONDS - now))})
        scheme, _, sent = request.headers.get("authorization", "").partition(" ")
        if scheme.lower() == "basic" and secrets.compare_digest(sent.strip().encode("utf-8", "replace"), self._sign_in()):
            self._wrong.pop(who, None)
            return None
        if sent:
            self._wrong.pop(who, None)
            if len(self._wrong) >= LOCKS:
                del self._wrong[next(iter(self._wrong))]
            self._wrong[who] = [*tries, now]
            self.refused(address, False, "password")
        return PlainTextResponse("Password needed", 401, {
            **HEADERS, "WWW-Authenticate": 'Basic realm="xdocs usage", charset="UTF-8"'})

    async def _show_page(self, request: Request) -> Response:
        return self._locked_out(request) or Response(
            self._page, media_type="text/html", headers={**HEADERS, "Content-Security-Policy": self._policy})

    async def _show_data(self, request: Request) -> Response:
        days, back = RANGES.get(request.query_params.get("range", ""), RANGES["7"])
        return await self._answer(request, lambda: JSONResponse(self.report(days, back), headers=HEADERS))

    async def _show_export(self, request: Request) -> Response:
        since = request.query_params.get("since", "")
        return await self._answer(request, lambda: StreamingResponse(
            self.export(since), media_type="application/json", headers=HEADERS))

    async def _show_logs(self, request: Request) -> Response:
        return await self._answer(request, lambda: self._logs(request.query_params))

    def _logs(self, asked: QueryParams) -> Response:
        log = asked.get("log", "server")
        try:
            limit = max(1, min(int(asked.get("lines", log_reader.LINES)), log_reader.MAX_LINES))
            around = max(0, min(int(asked.get("around", 0)), log_reader.MAX_AROUND))
        except ValueError:
            return JSONResponse({"error": "lines and around are whole numbers"}, 400, HEADERS)
        if log not in log_reader.LOGS:
            return JSONResponse({"error": f"log is one of: {', '.join(log_reader.LOGS)}"}, 400, HEADERS)
        return JSONResponse(log_reader.read_log(
            self._path.parent, log, asked.getlist("match"), around, limit,
            (self._password, self._sign_in().decode()), asked.get("older") == "1"), headers=HEADERS)

    async def _answer(self, request: Request, read: Callable[[], Response]) -> Response:
        refusal = self._locked_out(request)
        if refusal:
            return refusal
        try:
            return await anyio.to_thread.run_sync(read)
        except (OSError, sqlite3.Error) as error:
            logger.error(f"Usage page: {type(error).__name__} answering {request.url.path}")
            return JSONResponse({"error": type(error).__name__}, 503, HEADERS)


usage = Usage()
