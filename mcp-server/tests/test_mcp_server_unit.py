#!/usr/bin/env python3
"""Unit tests for MCP server functions."""

import asyncio
import ipaddress
import json
import re
import shutil
import sys
import tempfile
import time
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, Iterator, List, Optional, Tuple
from unittest.mock import MagicMock, patch

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

import apple_docs_mcp
from apple_docs_mcp import (
    EXPAND_FIELDS, EXPAND_TOKEN_CAP, FILE_CHUNKS_LIMIT, cut_text, escape_filter_value,
    estimate_tokens, expand_result, get_file_chunks, list_frameworks, search_apple_docs, RateLimitMiddleware,
    load_platform_networks,
)


class TestEscapeFilterValue(unittest.TestCase):
    """Test filter value escaping and sanitization."""

    def test_escape_quotes(self):
        """Test escaping double quotes."""
        result = escape_filter_value('test"value')
        self.assertEqual(result, 'test\\"value')

    def test_escape_backslashes(self):
        """Test escaping backslashes."""
        result = escape_filter_value("test\\value")
        self.assertEqual(result, "test\\\\value")

    def test_escape_both(self):
        """Test escaping both quotes and backslashes."""
        result = escape_filter_value('test\\"value')
        self.assertEqual(result, 'test\\\\\\"value')

    def test_max_length_truncation(self):
        """Test that values are truncated to max_length."""
        long_value = "a" * 200
        result = escape_filter_value(long_value, max_length=100)
        self.assertEqual(len(result), 100)

    def test_max_length_default(self):
        """Test default max_length of 100."""
        long_value = "a" * 150
        result = escape_filter_value(long_value)
        self.assertEqual(len(result), 100)

    def test_max_length_none_no_truncation(self):
        """Test max_length=None keeps the whole value (file paths)."""
        long_path = "documentation/" + "a" * 300 + ".md"
        result = escape_filter_value(long_path, max_length=None)
        self.assertEqual(result, long_path)

    def test_control_char_removal(self):
        """Test that control characters are removed."""
        result = escape_filter_value("test\x00\x01\x02value")
        self.assertEqual(result, "testvalue")

    def test_control_char_null_byte(self):
        """Test null byte removal."""
        result = escape_filter_value("before\x00after")
        self.assertEqual(result, "beforeafter")

    def test_newline_removal(self):
        """Test newline removal (control char)."""
        result = escape_filter_value("line1\nline2")
        self.assertNotIn("\n", result)

    def test_tab_removal(self):
        """Test tab removal (control char)."""
        result = escape_filter_value("col1\tcol2")
        self.assertNotIn("\t", result)

    def test_empty_string(self):
        """Test empty string handling."""
        result = escape_filter_value("")
        self.assertEqual(result, "")

    def test_none_handling(self):
        """Test None handling (returns as-is)."""
        result = escape_filter_value(None)
        self.assertIsNone(result)

    def test_normal_framework_name(self):
        """Test normal framework names pass through."""
        result = escape_filter_value("SwiftUI")
        self.assertEqual(result, "SwiftUI")

    def test_framework_with_hyphen(self):
        """Test framework names with hyphens."""
        result = escape_filter_value("Core-Data")
        self.assertEqual(result, "Core-Data")

    def test_unicode_preserved(self):
        """Test that unicode is preserved (printable chars)."""
        result = escape_filter_value("日本語")
        self.assertEqual(result, "日本語")


class TestRateLimitMiddleware(unittest.TestCase):
    """Test rate limiter functionality."""

    def setUp(self):
        """Set up test middleware."""
        self.app = MagicMock()
        self.middleware = RateLimitMiddleware(
            self.app, requests_per_minute=60, api_key="test_key"
        )

    def test_cleanup_stale_entries_removes_old(self):
        """Test that stale entries are removed."""
        now = time.time()
        old_time = now - 120  # 2 minutes ago (outside 60s window)

        # Add some old entries
        self.middleware.request_counts["192.168.1.1"] = [old_time, old_time]
        self.middleware.request_counts["192.168.1.2"] = [old_time]

        # Add a recent entry
        self.middleware.request_counts["192.168.1.3"] = [now - 30]  # 30s ago

        # Run cleanup
        window_start = now - 60
        self.middleware._cleanup_stale_entries(now, window_start)

        # Old IPs should be removed entirely
        self.assertNotIn("192.168.1.1", self.middleware.request_counts)
        self.assertNotIn("192.168.1.2", self.middleware.request_counts)

        # Recent IP should remain
        self.assertIn("192.168.1.3", self.middleware.request_counts)

    def test_cleanup_stale_entries_updates_timestamp(self):
        """Test that cleanup updates last_cleanup timestamp."""
        now = time.time()
        old_cleanup_time = self.middleware._last_cleanup

        self.middleware._cleanup_stale_entries(now, now - 60)

        self.assertEqual(self.middleware._last_cleanup, now)
        self.assertNotEqual(self.middleware._last_cleanup, old_cleanup_time)

    def test_cleanup_interval_default(self):
        """Test default cleanup interval is 5 minutes."""
        self.assertEqual(self.middleware._cleanup_interval, 300)

    def test_check_rate_limit_allows_under_limit(self):
        """Test that requests under limit are allowed.

        _check_rate_limit returns False when request is allowed (not rate limited).
        """
        # First request should always be allowed
        result = self.middleware._check_rate_limit("192.168.1.1")
        self.assertFalse(result)  # False = allowed

    def test_check_rate_limit_blocks_over_limit(self):
        """Test that requests over limit are blocked.

        _check_rate_limit returns True when rate limit is exceeded (should block).
        """
        client_ip = "192.168.1.1"

        # Fill up the rate limit
        now = time.time()
        self.middleware.request_counts[client_ip] = [now] * 60

        # Next request should be blocked
        result = self.middleware._check_rate_limit(client_ip)
        self.assertTrue(result)  # True = blocked

    def test_wait_is_until_the_window_has_room(self) -> None:
        """A refused caller is told when its window has room again (when the request that
        filled its limit leaves it, at least 1 s), and a request then succeeds."""
        client_ip = "192.168.1.1"
        self.middleware.request_counts[client_ip] = [960.5] + [990.0] * 59
        with patch.object(apple_docs_mcp.time, "time", return_value=1000.0):
            self.assertEqual(self.middleware._check_rate_limit(client_ip), 21)
        with patch.object(apple_docs_mcp.time, "time", return_value=1020.0):
            self.assertEqual(self.middleware._check_rate_limit(client_ip), 1)
        with patch.object(apple_docs_mcp.time, "time", return_value=1021.0):
            self.assertEqual(self.middleware._check_rate_limit(client_ip), 0)

    def test_check_rate_limit_cleans_old_entries(self):
        """Test that old entries are cleaned for current IP."""
        client_ip = "192.168.1.1"
        now = time.time()

        # Add old entries (outside window)
        self.middleware.request_counts[client_ip] = [now - 120, now - 90]

        # Make a new request
        result = self.middleware._check_rate_limit(client_ip)

        # Old entries should be cleaned, new one added
        self.assertEqual(len(self.middleware.request_counts[client_ip]), 1)
        self.assertFalse(result)  # False = allowed (under limit after cleanup)

    def test_is_authenticated_valid(self):
        """Test valid API key is accepted."""
        request = MagicMock()
        request.headers = {"authorization": "Bearer test_key"}

        result = self.middleware._is_authenticated(request)
        self.assertTrue(result)

    def test_is_authenticated_invalid(self):
        """Test invalid API key is rejected."""
        request = MagicMock()
        request.headers = {"authorization": "Bearer wrong_key"}

        result = self.middleware._is_authenticated(request)
        self.assertFalse(result)

    def test_is_authenticated_missing(self):
        """Test missing API key is rejected."""
        request = MagicMock()
        request.headers = {}

        result = self.middleware._is_authenticated(request)
        self.assertFalse(result)

    def test_is_authenticated_wrong_scheme(self):
        """Test wrong auth scheme is rejected."""
        request = MagicMock()
        request.headers = {"authorization": "Basic test_key"}

        result = self.middleware._is_authenticated(request)
        self.assertFalse(result)

    def test_get_client_ip_direct(self):
        """Test getting client IP from direct connection."""
        request = MagicMock()
        request.headers = {}
        request.client.host = "192.168.1.1"

        result = self.middleware._get_client_ip(request)
        self.assertEqual(result, "192.168.1.1")

    def test_get_client_ip_forwarded(self):
        """From our proxy (a private address), X-Forwarded-For's rightmost token, the one
        Caddy appends."""
        request = MagicMock()
        request.headers = {"x-forwarded-for": "10.0.0.1, 203.0.113.7"}
        request.client.host = "172.18.0.3"

        result = self.middleware._get_client_ip(request)
        self.assertEqual(result, "203.0.113.7")

    def test_get_client_ip_forwarded_from_public_peer_ignored(self):
        """A caller reaching the server's port directly can't choose its address (or pose
        as a platform's) with X-Forwarded-For: its own address counts."""
        request = MagicMock()
        request.headers = {"x-forwarded-for": "160.79.104.9"}
        request.client.host = "8.8.8.8"  # routable (Python counts the documentation ranges private)

        result = self.middleware._get_client_ip(request)
        self.assertEqual(result, "8.8.8.8")

    def test_get_client_ip_forwarded_not_an_address(self):
        """A forwarded token that isn't an address (it would key a bucket and the log line)
        counts as the proxy's own address; a valid one is normalized."""
        request = MagicMock()
        request.client.host = "172.18.0.3"
        request.headers = {"x-forwarded-for": "8.8.8.8, \nRate limit forged-line"}
        self.assertEqual(self.middleware._get_client_ip(request), "172.18.0.3")
        request.headers = {"x-forwarded-for": "10.0.0.1, 2001:DB8::0001 "}
        self.assertEqual(self.middleware._get_client_ip(request), "2001:db8::1")

    def test_limits_memoized_and_cleared(self):
        """An address's limit is looked up once, and forgotten with the stale entries."""
        middleware = RateLimitMiddleware(
            self.app, requests_per_minute=60, platform_requests_per_minute=1000,
            platform_networks=(ipaddress.ip_network("160.79.104.0/21"),),
        )
        self.assertEqual(middleware._limit_for("160.79.104.9"), 1000)
        self.assertEqual(middleware._limits, {"160.79.104.9": 1000})
        middleware._cleanup_stale_entries(time.time(), time.time() - 60)
        self.assertEqual(middleware._limits, {})

    def test_platform_addresses_get_platform_limit(self):
        """An address in a platform's published ranges gets the platform limit; any other
        address, and one that isn't an address, the ordinary one."""
        middleware = RateLimitMiddleware(
            self.app, requests_per_minute=60, platform_requests_per_minute=1000,
            platform_networks=tuple(load_platform_networks("160.79.104.0/21", "/nonexistent.json")),
        )
        now = time.time()
        middleware.request_counts["160.79.104.9"] = [now] * 60
        self.assertFalse(middleware._check_rate_limit("160.79.104.9"))
        middleware.request_counts["160.79.104.9"] = [now] * 1000
        self.assertTrue(middleware._check_rate_limit("160.79.104.9"))
        middleware.request_counts["198.51.100.20"] = [now] * 60
        self.assertTrue(middleware._check_rate_limit("198.51.100.20"))
        self.assertEqual(middleware._limit_for("unknown"), 60)

    def test_platform_limit_defaults_to_ordinary_limit(self):
        """Without a platform limit, platform addresses get the ordinary one."""
        middleware = RateLimitMiddleware(self.app, requests_per_minute=60,
                                         platform_networks=(ipaddress.ip_network("160.79.104.0/21"),))
        self.assertEqual(middleware._limit_for("160.79.104.9"), 60)


class TestLoadPlatformNetworks(unittest.TestCase):
    """The platforms' published address ranges."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)

    def write(self, text: str) -> str:
        path = str(Path(self.tmp) / "ranges.json")
        Path(path).write_text(text, encoding="utf-8")
        return path

    def test_cidrs_and_file_prefixes(self):
        """Both lists load; entries that don't parse are skipped."""
        path = self.write('{"creationTime": "2026-11-06", "prefixes": [{"ipv4Prefix": "13.65.138.112/28"}, '
                          '{"ipv6Prefix": "2603:1030::/32"}, {"ipv4Prefix": "not-a-net"}, {"other": 1}, "x"]}')
        networks = load_platform_networks("160.79.104.0/21, bogus,153.61.208.0/20", path)
        self.assertEqual([str(n) for n in networks],
                         ["160.79.104.0/21", "153.61.208.0/20", "13.65.138.112/28", "2603:1030::/32"])

    def test_missing_or_malformed_file_keeps_cidrs(self):
        """A file that's missing, isn't JSON, has no prefixes or prefixes that aren't a list
        adds nothing (and never raises: the server would fail to start)."""
        for text in ("<html>blocked</html>", '{"x": 1}', '{"prefixes": null}', '{"prefixes": 5}',
                     '{"prefixes": "10.0.0.0/8"}', "[1, 2]"):
            self.assertEqual([str(n) for n in load_platform_networks("160.79.104.0/21", self.write(text))],
                             ["160.79.104.0/21"], text)
        for path in ("/nonexistent/ranges.json",):
            self.assertEqual([str(n) for n in load_platform_networks("160.79.104.0/21", path)],
                             ["160.79.104.0/21"])

    def test_committed_openai_ranges_load(self):
        """The committed chatgpt-connectors.json (the image's fallback) parses whole."""
        path = str(Path(apple_docs_mcp.__file__).parent / "chatgpt-connectors.json")
        networks = load_platform_networks("", path)
        with open(path, encoding="utf-8") as f:
            self.assertEqual(len(networks), len(json.load(f)["prefixes"]))
        self.assertGreater(len(networks), 0)


_FILTER_RE = re.compile(r'(\w+) = "((?:[^"\\]|\\.)*)"')
_NUMBER_FILTER_RE = re.compile(r'(\w+) = (-?\d+)(?![\w.])')
_IN_FILTER_RE = re.compile(r'(\w+) IN \[([^\]]*)\]')
_STARTS_WITH_FILTER_RE = re.compile(r'(\w+) STARTS WITH "((?:[^"\\]|\\.)*)"')
_IS_EMPTY_FILTER_RE = re.compile(r'(\w+) IS EMPTY')
_OR_GROUP_RE = re.compile(r'\(((?:"(?:[^"\\]|\\.)*"|[^()"])+ OR (?:"(?:[^"\\]|\\.)*"|[^()"])+)\)')
_QUOTED_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')


def _unescape(value: str) -> str:
    return re.sub(r"\\(.)", r"\1", value).lower()


class FakeDocument:
    """A Meilisearch Document: iterable as (key, value) pairs, with no .get()."""

    def __init__(self, data: Dict[str, Any]) -> None:
        self.__dict__.update(data)

    def __iter__(self) -> Iterator[Tuple[str, Any]]:
        return iter(self.__dict__.items())


class FakeIndex:
    """An index's documents, answering the calls the tools make.

    search: the documents whose title or content holds the query (all for ""), in
    list order (their rank), filtered, made distinct and limited; with showRankingScore,
    a hit's _rankingScore is its document's (default 1.0); with facets, the
    facetDistribution of every match. get_documents: the documents the filter matches. A
    filter (=, IN, STARTS WITH, IS EMPTY, (a OR b), joined by AND) compares values ignoring
    case (= matches any item of a list), as Meilisearch does, and matches an escaped
    backslash or quote literally, as v1.60 does in searches and documents fetches alike (a
    search parses its filter, renders it and parses it again, and since v1.50 the render
    escapes each value again; v1.49's left a backslash unescaped, so a search failed on one
    or misread it). Unlike Meilisearch, a field a document lacks counts as empty (IS EMPTY).
    """

    def __init__(self, documents: List[Dict[str, Any]]) -> None:
        self.documents = documents
        self.searches: List[Dict[str, Any]] = []
        self.fetches: List[Dict[str, Any]] = []
        self.multi_searches: List[List[Dict[str, Any]]] = []  # the queries of each /multi-search request

    @staticmethod
    def _values(doc: Dict[str, Any], field: str) -> List[str]:
        """The values a document has in a field (each item of a list), lowercased."""
        value = doc.get(field, "")
        return [str(item).lower() for item in (value if isinstance(value, list) else [value])]

    @staticmethod
    def _matches(doc: Dict[str, Any], filter_expr: Optional[str]) -> bool:
        expr = filter_expr or ""
        # (a OR b): one of its clauses
        for group in _OR_GROUP_RE.findall(expr):
            if not any(FakeIndex._matches(doc, clause) for clause in group.split(" OR ")):
                return False
        expr = _OR_GROUP_RE.sub("", expr)
        for field in _IS_EMPTY_FILTER_RE.findall(expr):
            if doc.get(field):
                return False
        for field, values in _IN_FILTER_RE.findall(expr):
            # (a list field matches when any of its items does)
            if not set(FakeIndex._values(doc, field)) & {_unescape(v) for v in _QUOTED_RE.findall(values)}:
                return False
        for field, value in _STARTS_WITH_FILTER_RE.findall(expr):
            if not str(doc.get(field, "")).lower().startswith(_unescape(value)):
                return False
        for field, number in _NUMBER_FILTER_RE.findall(expr):
            if number not in FakeIndex._values(doc, field):
                return False
        for field, value in _FILTER_RE.findall(_IN_FILTER_RE.sub("", expr)):
            if _unescape(value) not in FakeIndex._values(doc, field):
                return False
        return True

    @staticmethod
    def _project(doc: Dict[str, Any], fields: Optional[List[str]]) -> Dict[str, Any]:
        return {k: v for k, v in doc.items() if fields is None or k in fields}

    def search(self, query: str, params: Dict[str, Any]) -> Dict[str, Any]:
        self.searches.append(dict(params, q=query))
        text = query.lower().strip()
        hits = [d for d in self.documents if self._matches(d, params.get("filter"))
                and (text in d.get("title", "").lower() or text in d.get("content", "").lower())]
        facets = {field: dict(Counter(str(d.get(field)) for d in hits if d.get(field) is not None))
                  for field in params.get("facets", [])}
        if params.get("distinct"):
            seen = set()
            unique = []
            for doc in hits:
                if doc.get(params["distinct"]) not in seen:
                    seen.add(doc.get(params["distinct"]))
                    unique.append(doc)
            hits = unique
        hits = hits[:params.get("limit", 20)]
        projected = [self._project(d, params.get("attributesToRetrieve")) for d in hits]
        if params.get("showRankingScore"):
            for hit, doc in zip(projected, hits):
                hit["_rankingScore"] = doc.get("_rankingScore", 1.0)
        return {"hits": projected, **({"facetDistribution": facets} if facets else {})}

    def multi_search(self, queries: List[Dict[str, Any]]) -> Dict[str, Any]:
        """A /multi-search request: each query searched in turn, as search does."""
        self.multi_searches.append(queries)
        return {"results": [self.search(query["q"], {k: v for k, v in query.items() if k not in ("q", "indexUid")})
                            for query in queries]}

    def get_documents(self, params: Dict[str, Any]) -> SimpleNamespace:
        self.fetches.append(dict(params))
        matches = [d for d in self.documents if self._matches(d, params.get("filter"))
                   and ("ids" not in params or d.get("id") in params["ids"])]
        limit = params.get("limit", 20)
        return SimpleNamespace(
            results=[FakeDocument(self._project(d, params.get("fields"))) for d in matches[:limit]],
            total=len(matches), offset=0, limit=limit)


def page_documents(file_path: str, pieces: List[str], title: str = "Concurrency",
                   framework: str = "Swift-Book", kind: str = "article",
                   index_gen: Optional[str] = None) -> List[Dict[str, Any]]:
    """The documents the indexer makes of one file: one per piece (chunk), stamped with
    the run's index_gen when given (an index built before it has none)."""
    return [{"id": f"{abs(hash(file_path))}_chunk_{i}", "title": title, "api_name": title,
             "framework": framework, "kind": kind, "overview": "", "file_path": file_path,
             "url": "https://example.com/" + file_path, "content": piece,
             "chunk_index": i, "total_chunks": len(pieces),
             **({"index_gen": index_gen} if index_gen else {})}
            for i, piece in enumerate(pieces)]


PATH = "documentation/Swift-Book/LanguageGuide/Concurrency.md"
# Three ~9K-token parts: together over EXPAND_TOKEN_CAP, any two under it
LONG_BODIES = [f"word{i} " * 6000 + "\n" for i in range(3)]
LONG_PIECES = [f"## Section {i}\n\n" + body for i, body in enumerate(LONG_BODIES)]


# The fields the indexer makes filterable (scripts/index_to_meilisearch.py INDEX_SETTINGS)
FILTERABLE = ["framework", "platforms", "kind", "file_path", "api_name",
              "api_name_unprefixed", "linked_by", "is_chunk", "chunk_index", "index_gen"]


class ToolTestCase(unittest.TestCase):
    """Runs the tools against a FakeIndex, and resolves local links against a docs
    directory of the test's own (empty unless the test calls use_docs)."""

    def setUp(self) -> None:
        self.use_docs([])

    def use_docs(self, files: List[str]) -> str:
        """A docs directory holding these files (paths under documentation/), as the
        server's DOCUMENTATION_PATH; returns its path."""
        root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, root)
        for path in files:
            full = Path(root, path.removeprefix("documentation/"))
            full.parent.mkdir(parents=True, exist_ok=True)
            full.write_text(f"# {full.stem}\n")
        patcher = patch.object(apple_docs_mcp, "DOCUMENTATION_PATH", root)
        patcher.start()
        self.addCleanup(patcher.stop)
        return root

    def use_index(self, documents: List[Dict[str, Any]]) -> FakeIndex:
        index = FakeIndex(documents)
        # The framework counts are this index's (get_framework_counts caches them), and it
        # filters on every field the indexer makes filterable
        for name, value in (("meili_index", index), ("meili_search_client", index),
                            ("ensure_meilisearch_connection", lambda: True),
                            ("_frameworks_cache", None), ("filterable_attributes", lambda: FILTERABLE)):
            patcher = patch.object(apple_docs_mcp, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        return index


class TestSearchDistinct(ToolTestCase):
    """search_apple_docs returns one hit per file, showing which part of a long page matched."""

    def test_one_result_per_file_with_its_part(self) -> None:
        pieces = ["# Concurrency\n\nasync let intro\n", "## Async let\n\nasync let details\n",
                  "## Actors\n\nasync let and actors\n"]
        chunks = page_documents(PATH, pieces)
        task = page_documents("documentation/Swift/task.md", ["# Task\n\nasync let child tasks\n"],
                              title="Task", framework="Swift", kind="struct")
        # Chunk 1 ranks best, so it is the page's hit (and the part that best matches)
        chunks = [dict(chunk, _rankingScore=1.0 if chunk["chunk_index"] == 1 else 0.9) for chunk in chunks]
        index = self.use_index([chunks[1], chunks[0], task[0], chunks[2]])

        result = search_apple_docs("async let", summary_mode=True)

        self.assertEqual(index.searches[0]["distinct"], "file_path")
        self.assertIn("chunk_index", index.searches[0]["attributesToRetrieve"])
        self.assertIn("total_chunks", index.searches[0]["attributesToRetrieve"])
        paths = re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)
        self.assertEqual(sorted(paths), sorted([PATH, "documentation/Swift/task.md"]))
        self.assertIn("Showing 1-2 of 2 results", result)
        self.assertRegex(result, r"(?m)^Framework: Swift-Book \| Type: article \| Part 2 of 3$")
        # A page indexed as one document has no part
        self.assertRegex(result, r"(?m)^Framework: Swift \| Type: struct$")

    def test_availability_ends_the_framework_line_and_a_platform_shows_its_own(self) -> None:
        pieces = ["# Concurrency\n\nasync let intro\n", "## Async let\n\nasync let details\n"]
        availability = "iOS, iPadOS 16.0+; macOS 13.0+ (deprecated 15.0)"
        chunks = [dict(chunk, availability=availability, platforms=["ios", "ipados", "macos"])
                  for chunk in page_documents(PATH, pieces)]
        bare = dict(symbol_doc("documentation/Swift/task.md", "Task", "Swift", kind="struct"))
        self.use_index([chunks[1], bare])

        result = search_apple_docs("async let", summary_mode=True)
        self.assertRegex(result, rf"(?m)^Framework: Swift-Book \| Type: article \| Part 2 of 2"
                                 rf" \| Availability: {re.escape(availability)}$")
        # Without availability the line is as before
        self.assertRegex(search_apple_docs("Task", summary_mode=True), r"(?m)^Framework: Swift \| Type: struct$")
        # A platform's own entry only, whatever the case it is given in
        # (the page has no deprecation of its own: the macOS entry's mark makes it deprecated there)
        for platform, shown, label in (("macOS", "macOS 13.0+ (deprecated 15.0)", " \\| Deprecated"),
                                       ("iPadOS", "iPadOS 16.0+", "")):
            self.assertRegex(search_apple_docs("async let", platform=platform, summary_mode=True),
                             rf"(?m)^Framework: Swift-Book \| Type: article{label} \| Part 2 of 2"
                             rf" \| Availability: {re.escape(shown)}$")


ALL_PLATFORMS = ["iOS", "iPadOS", "Mac Catalyst", "macOS", "tvOS", "visionOS", "watchOS"]


def symbol_doc(file_path: str, title: str, framework: str = "UIKit", kind: str = "class",
               rank: float = 1.0, api_name: Optional[str] = None, url: Optional[str] = None,
               platforms: Optional[List[str]] = None) -> Dict[str, Any]:
    """One single-document page, with the _rankingScore a search gives it."""
    return {"id": str(abs(hash(file_path))), "title": title,
            "api_name": api_name if api_name is not None else title.split("(")[0],
            "framework": framework, "kind": kind, "overview": f"About {title}.", "file_path": file_path,
            "url": url or "https://developer.apple.com/" + file_path, "content": f"# {title}\n",
            "chunk_index": 0, "total_chunks": 1, "_rankingScore": rank,
            **({"platforms": platforms} if platforms is not None else {})}


def result_titles(result: str) -> List[str]:
    """The titles of a search_apple_docs result list, in rank order (without their %)."""
    return re.findall(r"(?m)^## \d+\. (.*) \(\d+%\)$", result)


def name_searches(index: "FakeIndex") -> List[Dict[str, Any]]:
    """The searches an index got, without get_framework_counts' (any query looks up the
    frameworks it names: named_frameworks, NamedPages.join_module; so does a framework parameter)."""
    return [search for search in index.searches if not (search["q"] == "" and search.get("limit") == 0)]


class TestLinkLabels(ToolTestCase):
    """A result's link is labelled by its URL's host."""

    def test_label_names_the_host(self) -> None:
        self.assertEqual(apple_docs_mcp.link_label("https://developer.apple.com/documentation/swiftui/text"),
                         "View on Apple Developer")
        self.assertEqual(apple_docs_mcp.link_label("https://github.com/swiftlang/swift-book/blob/main/x.md"),
                         "View on GitHub")
        self.assertEqual(apple_docs_mcp.link_label("https://www.github.com/a"), "View on GitHub")
        self.assertEqual(apple_docs_mcp.link_label("https://ml-explore.github.io/mlx/build/html/index.html"),
                         "View on ml-explore.github.io")
        self.assertEqual(apple_docs_mcp.link_label("not a url"), "View on source")

    def test_link_urls_are_valid_markdown(self) -> None:
        link_url = apple_docs_mcp.link_url
        # A space (a GitHub file named "Configuration File.md", scraped before its URL was
        # encoded) ends a link's destination
        self.assertEqual(link_url("https://github.com/swiftlang/sourcekit-lsp/blob/main/Documentation/"
                                  "Configuration File.md"),
                         "https://github.com/swiftlang/sourcekit-lsp/blob/main/Documentation/Configuration%20File.md")
        # Paired parentheses, escapes, delimiters and quotes Apple uses stay
        for url in ("https://developer.apple.com/documentation/swift/'...(_:_:)",
                    "https://developer.apple.com/documentation/swiftui/view/frame(width:height:alignment:)",
                    "https://h.test/a%20b?q=1&r=[2]#f", "https://h.test/x/Configuration%20File.md"):
            self.assertEqual(link_url(url), url)
        # Unpaired ones (Apple cuts a long symbol's URL inside its argument list) leave no link
        self.assertEqual(link_url("https://developer.apple.com/documentation/metal/x/draw(_:patchstart:patch-4mdz8"),
                         "https://developer.apple.com/documentation/metal/x/draw%28_:patchstart:patch-4mdz8")
        self.assertEqual(link_url("https://h.test/a)b(c"), "https://h.test/a%29b%28c")
        self.assertEqual(link_url("https://h.test/caf\u00e9 <x>"), "https://h.test/caf%C3%A9%20%3Cx%3E")

    def test_a_result_link_with_a_space_is_encoded(self) -> None:
        url = "https://github.com/swiftlang/sourcekit-lsp/blob/main/Documentation/Configuration File.md"
        self.use_index([symbol_doc("documentation/sourcekit-lsp/Documentation/Configuration File.md",
                                   "Configuration File", "sourcekit-lsp", kind="article", url=url)])
        result = search_apple_docs("Configuration", summary_mode=True)
        self.assertIn("[View on GitHub](https://github.com/swiftlang/sourcekit-lsp/blob/main/Documentation/"
                      "Configuration%20File.md)\n", result)

    def test_search_results_carry_the_label(self) -> None:
        mlx = "https://ml-explore.github.io/mlx/build/html/python/array.html"
        self.use_index([symbol_doc("documentation/MLX/python/array.md", "array", "MLX", url=mlx),
                        symbol_doc("documentation/Swift/array.md", "Array", "Swift", kind="struct",
                                   url="https://developer.apple.com/documentation/swift/array")])
        result = search_apple_docs("array", summary_mode=True)
        self.assertIn(f"[View on ml-explore.github.io]({mlx})", result)
        self.assertIn("[View on Apple Developer](https://developer.apple.com/documentation/swift/array)", result)


class TestRanking(ToolTestCase):
    """Results are ordered by Meilisearch's _rankingScore plus exact-title boosts."""

    def test_meilisearch_order_decides_without_a_title_match(self) -> None:
        self.use_index([symbol_doc("documentation/A/b.md", "Second", rank=0.8),
                        symbol_doc("documentation/A/a.md", "First", rank=0.9)])
        # Neither title is the query: the higher _rankingScore comes first
        self.assertEqual(result_titles(search_apple_docs("s", summary_mode=True)), ["First", "Second"])

    def test_the_title_asked_for_beats_methods_meilisearch_scores_alike(self) -> None:
        methods = [symbol_doc(f"documentation/AVFoundation/delegate/urlsession-{i}.md",
                              f"urlSession(_:task{i}:)", "AVFoundation", kind="method") for i in range(3)]
        lower = symbol_doc("documentation/X/y/urlsession.md", "urlsession", "X", kind="property")
        session = symbol_doc("documentation/Foundation/urlsession.md", "URLSession", "Foundation")
        self.use_index(methods + [lower, session])
        titles = result_titles(search_apple_docs("URLSession", summary_mode=True))
        # Exact case, then any case, then the functions of that name
        self.assertEqual(titles[:2], ["URLSession", "urlsession"])
        self.assertEqual(sorted(titles[2:]), sorted(m["title"] for m in methods))

    def test_a_function_of_that_name_beats_a_better_scored_mention(self) -> None:
        article = symbol_doc("documentation/SwiftUI/animating-views.md", "Animating views with withAnimation",
                             "SwiftUI", kind="article", rank=0.95)
        function = symbol_doc("documentation/SwiftUI/withanimation.md", "withAnimation(_:_:)", "SwiftUI",
                              kind="function", rank=0.9)
        self.use_index([article, function])
        self.assertEqual(result_titles(search_apple_docs("withAnimation", summary_mode=True)),
                         ["withAnimation(_:_:)", "Animating views with withAnimation"])

    def test_the_page_a_file_name_query_names_comes_first(self) -> None:
        key = "com.apple.developer.associated-domains"
        page = dict(symbol_doc(f"documentation/BundleResources/Entitlements/{key}.md", "Associated Domains Entitlement",
                               "BundleResources", kind="property", rank=0.9), content=key)
        other = dict(symbol_doc("documentation/Xcode/configuring-domains.md", "Configuring domains", "Xcode",
                                kind="article", rank=1.0), content=key)
        self.use_index([other, page])
        self.assertEqual(result_titles(search_apple_docs(key, summary_mode=True)),
                         ["Associated Domains Entitlement", "Configuring domains"])
        # Words are no file name
        self.assertLess(apple_docs_mcp.calculate_relevance_score(dict(page, _rankingScore=0.9), "associated domains"),
                        0.9 * 0.8 + apple_docs_mcp.TITLE_EXACT_BOOST)

    def test_scores_stay_between_0_and_1(self) -> None:
        exact = apple_docs_mcp.calculate_relevance_score({"title": "Text", "_rankingScore": 1.0}, "Text")
        self.assertEqual(exact, 1.0)
        self.assertEqual(apple_docs_mcp.calculate_relevance_score({"title": "Other", "_rankingScore": 1.0}, "Text"),
                         0.8)
        self.assertEqual(apple_docs_mcp.calculate_relevance_score({"title": "Other"}, "Text"), 0.0)

    def test_a_deprecated_page_ranks_lower_where_its_deprecation_summary_matched(self) -> None:
        score = apple_docs_mcp.calculate_relevance_score
        factor = apple_docs_mcp.DEPRECATED_RANKING_FACTOR
        summary = ("Use the [`UNUserNotificationCenter`](../../UserNotifications/unusernotificationcenter.md) "
                   "class to schedule local notifications instead.")
        method = {"title": "scheduleLocalNotification(_:)", "api_name": "scheduleLocalNotification",
                  "kind": "method", "deprecated": True, "deprecation": summary, "_rankingScore": 1.0}
        # Its name holds the words, but a deprecated page gets no title_words_boost (a current one does)
        words = apple_docs_mcp.TITLE_WORDS_BOOST
        self.assertEqual(score(dict(method, deprecated=False, deprecation=None), "schedule local notification"),
                         round(0.8 + words, 6))
        self.assertEqual(score(method, "schedule local notification"), round(0.8 * factor, 6))
        # A word the summary doesn't hold: the page's own text matched
        self.assertEqual(score(method, "schedule local notification delivery"), 0.8)
        # A link's destination isn't the summary's text
        self.assertEqual(score(method, "unusernotificationcenter md"), 0.8)
        # Deprecated without a summary, or named by the query (a title or named-symbol boost)
        self.assertEqual(score(dict(method, deprecation=None), "schedule local notification"), 0.8)
        self.assertEqual(score(method, "scheduleLocalNotification"), 1.0)
        self.assertEqual(score(dict(method, title="UILocalNotification", api_name="UILocalNotification"),
                               "UILocalNotification schedule local notification"), 0.9)
        # SwiftUI's Alert: its summary names its replacement, not what "show an alert" asks
        alert = {"title": "Alert", "api_name": "Alert", "kind": "struct", "deprecated": True,
                 "deprecation": "Use a [`View`](./view.md) modifier like [`alert(_:isPresented:actions:)`]"
                                "(./view/alert%28_,ispresented,actions%29-8584l.md) instead.", "_rankingScore": 1.0}
        self.assertEqual(score(alert, "show an alert"), 0.8)
        # The current page outranks the deprecated one the search scored higher, which is
        # marked deprecated with what to use instead
        deprecated = dict(symbol_doc("documentation/UIKit/uiapplication/schedulelocalnotification(_).md",
                                     "scheduleLocalNotification(_:)", "UIKit", kind="method", rank=0.95),
                          deprecated=True, deprecation=summary)
        article = symbol_doc("documentation/UserNotifications/scheduling-a-notification-locally-from-your-app.md",
                             "Scheduling a notification locally from your app", "UserNotifications",
                             kind="article", rank=0.9)
        self.use_index([dict(doc, content="Use it to schedule local notification requests.")
                        for doc in (deprecated, article)])
        result = search_apple_docs("schedule local notification", summary_mode=True)
        self.assertEqual(result_titles(result),
                         ["Scheduling a notification locally from your app", "scheduleLocalNotification(_:)"])
        self.assertIn("Framework: UIKit | Type: method | Deprecated\nPath:", result)
        self.assertIn("\n\nDeprecated: Use the `UNUserNotificationCenter`", result)
        self.assertIn("Framework: UserNotifications | Type: article\n", result)

    def test_a_query_naming_the_framework_matches_the_title(self) -> None:
        swiftui = symbol_doc("documentation/SwiftUI/button.md", "Button", "SwiftUI", kind="struct", rank=0.94)
        article = symbol_doc("documentation/WidgetKit/swiftui-views.md", "SwiftUI views for widgets",
                             "WidgetKit", kind="article", rank=0.98)
        uikit = symbol_doc("documentation/UIKit/button.md", "Button", "UIKit", kind="property", rank=0.95)
        self.use_index([dict(doc, content="Button SwiftUI") for doc in (article, uikit, swiftui)])
        result = search_apple_docs("Button SwiftUI", summary_mode=True)
        # SwiftUI's Button: its title is the rest of the query, which beats UIKit's Button,
        # a symbol only named by one word of the query (named_symbol_boost)
        paths = re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)
        self.assertEqual(paths, [swiftui["file_path"], uikit["file_path"], article["file_path"]])
        self.assertIn("## 1. Button (95%)", result)
        self.assertIn("## 2. Button (89%)", result)

    def test_a_query_naming_the_framework_in_several_words(self) -> None:
        container = symbol_doc("documentation/CoreData/nspersistentcontainer.md", "NSPersistentContainer",
                               "CoreData", rank=0.96)
        article = symbol_doc("documentation/CoreData/loading-a-feed.md", "Loading and displaying a large data feed",
                             "CoreData", kind="article", rank=0.99)
        self.use_index([dict(doc, content="Core Data NSPersistentContainer") for doc in (article, container)])
        titles = result_titles(search_apple_docs("Core Data NSPersistentContainer", summary_mode=True))
        self.assertEqual(titles, ["NSPersistentContainer", "Loading and displaying a large data feed"])

    def test_without_framework_words(self) -> None:
        rest = apple_docs_mcp.without_framework_words
        self.assertEqual(rest("Core Data NSPersistentContainer", "CoreData"), "NSPersistentContainer")
        self.assertEqual(rest("MLModel Core ML", "CoreML"), "MLModel")
        self.assertEqual(rest("App Intents AppShortcutsProvider", "AppIntents"), "AppShortcutsProvider")
        self.assertEqual(rest("Button SwiftUI", "SwiftUI"), "Button")
        self.assertEqual(rest("ML Stable Diffusion pipeline", "ml-stable-diffusion"), "pipeline")
        # Only whole words that spell the whole name, in order; all of the query if nothing is left
        self.assertEqual(rest("Core Animation CALayer", "CoreData"), "Core Animation CALayer")
        self.assertEqual(rest("Data Core stack", "CoreData"), "Data Core stack")
        self.assertEqual(rest("CoreDataStack", "CoreData"), "CoreDataStack")
        self.assertEqual(rest("Core Data", "CoreData"), "Core Data")
        self.assertEqual(rest("Button", ""), "Button")

    def test_a_page_titled_with_the_question_keeps_its_boost(self) -> None:
        overview = symbol_doc("documentation/coremltools/source/overview-coremltools.md", "What Is Core ML Tools?",
                              "coremltools", kind="article", rank=0.99)
        faqs = symbol_doc("documentation/coremltools/source/faqs.md", "Core ML Tools FAQs", "coremltools",
                          kind="article", rank=0.995)
        index = self.use_index([dict(doc, content="Core ML Tools") for doc in (faqs, overview)])
        for question in ("What Is Core ML Tools?", "What Is Core ML Tools"):
            index.searches.clear()
            result = search_apple_docs(question, summary_mode=True)
            # The question words aren't searched for, but the title is still the query asked
            self.assertEqual(index.searches[0]["q"], "Core ML Tools")
            self.assertEqual(result_titles(result), ["What Is Core ML Tools?", "Core ML Tools FAQs"])

    def test_equal_scores_go_shortest_path_first(self) -> None:
        override = symbol_doc("documentation/UIKit/uisplitviewcontroller/viewdidload.md", "viewDidLoad()",
                              kind="method")
        base = symbol_doc("documentation/UIKit/uiviewcontroller/viewdidload.md", "viewDidLoad()", kind="method")
        self.use_index([override, base])
        result = search_apple_docs("viewDidLoad", summary_mode=True)
        paths = re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)
        self.assertEqual(paths, [base["file_path"], override["file_path"]])

    def test_equal_scores_in_two_frameworks_go_to_the_page_on_more_platforms(self) -> None:
        # The same class in two frameworks: the whole path would favor the shorter directory name
        js = symbol_doc("documentation/tvmljs/userdefaults.md", "UserDefaults", "tvmljs", platforms=["tvOS"])
        foundation = symbol_doc("documentation/Foundation/userdefaults.md", "UserDefaults", "Foundation",
                                platforms=ALL_PLATFORMS)
        # Within a framework the shorter path still comes first, whatever the platforms
        member = symbol_doc("documentation/tvmljs/a/userdefaults.md", "UserDefaults", "tvmljs",
                            platforms=ALL_PLATFORMS)
        self.use_index([js, member, foundation])
        result = search_apple_docs("UserDefaults", summary_mode=True)
        paths = re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)
        self.assertEqual(paths, [foundation["file_path"], js["file_path"], member["file_path"]])

    def test_equal_scores_go_to_the_shallower_path_before_the_shorter(self) -> None:
        # A type at its framework's root before another source's page one folder down,
        # though that page's path is shorter
        swift = symbol_doc("documentation/FoundationModels/languagemodelsession.md", "LanguageModelSession",
                           "FoundationModels", platforms=ALL_PLATFORMS)
        python = symbol_doc("documentation/apple-fm-sdk/api/session.md", "LanguageModelSession", "apple-fm-sdk",
                            kind="article")
        self.use_index([python, swift])
        result = search_apple_docs("LanguageModelSession", summary_mode=True)
        paths = re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)
        self.assertEqual(paths, [swift["file_path"], python["file_path"]])

    def test_a_type_past_the_top_matches_joins_them(self) -> None:
        # Meilisearch ranks every page titled "data" alike, in index order: the top matches
        # are all properties, and Foundation's Data comes after them
        properties = [symbol_doc(f"documentation/AVFAudio/class{i}/data.md", "data", "AVFAudio", kind="property")
                      for i in range(100)]
        data = symbol_doc("documentation/Foundation/data.md", "Data", "Foundation", kind="struct")
        index = self.use_index(properties + [data])
        result = search_apple_docs("Data", summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["Data", "data"])
        self.assertIn("Showing 1-10 of 101 results (ranked from the top 100 matches and the types named 'Data')\n",
                      result)
        types = index.searches[1]
        self.assertEqual((types["q"], types["filter"], types["limit"], types["distinct"]),
                         ("Data", f'api_name = "Data" AND {apple_docs_mcp.TYPE_KINDS_FILTER}',
                          apple_docs_mcp.SYMBOL_CANDIDATES, "file_path"))
        # The search's filters apply to the types too
        index.searches.clear()
        search_apple_docs("Data", framework="AVFAudio", summary_mode=True)
        self.assertEqual(index.searches[1]["filter"],
                         f'framework = "AVFAudio" AND api_name = "Data" AND {apple_docs_mcp.TYPE_KINDS_FILTER}')
        # A query of several words is no name (only the name its words spell is searched
        # for: TestSpelledNames, and the types it spells without a prefix: TestUnprefixedNames);
        # top matches that weren't cut hold every match (with a framework, the types named so
        # after a prefix are looked up too)
        index = self.use_index([dict(doc, content="data stream") for doc in properties] + [data])
        search_apple_docs("data stream", summary_mode=True)
        search_apple_docs("Data", framework="Foundation", summary_mode=True)
        self.assertEqual([(s["q"], s.get("filter")) for s in name_searches(index)],
                         [("data stream", None), ("datastream", 'api_name = "datastream"'),
                          ("", 'api_name_unprefixed IN ["datastream"] AND ' + apple_docs_mcp.TYPE_KINDS_FILTER),
                          ("Data", 'framework = "Foundation"'),
                          ("", 'framework = "Foundation" AND api_name_unprefixed IN ["Data"] AND '
                               + apple_docs_mcp.TYPE_KINDS_FILTER)])

    def test_a_lowercase_name_matches_titles_in_any_case(self) -> None:
        # "color" says nothing about case: every page titled so gets the exact boost, and
        # the more general page comes first (the type at its framework's root, then the one
        # on more platforms), not the color properties Meilisearch ranks alike
        properties = [symbol_doc(f"documentation/AppKit/nscolorwell{i}/color.md", "color", "AppKit",
                                 kind="property", platforms=["macOS"]) for i in range(3)]
        color = symbol_doc("documentation/SwiftUI/color.md", "Color", "SwiftUI", kind="struct",
                           platforms=ALL_PLATFORMS)
        self.use_index(properties + [color])
        result = search_apple_docs("color", summary_mode=True)
        self.assertEqual(result_titles(result), ["Color", "color", "color", "color"])
        self.assertIn("## 1. Color (100%)", result)
        # A name with a capital still asks for that case: the other case comes after it
        self.assertEqual(apple_docs_mcp.title_boost("color", "Color"), apple_docs_mcp.TITLE_NOCASE_BOOST)
        self.assertEqual(apple_docs_mcp.title_boost("Color", "color"), apple_docs_mcp.TITLE_EXACT_BOOST)
        self.assertEqual(apple_docs_mcp.title_boost("urlSession", "URLSession"), apple_docs_mcp.TITLE_NOCASE_BOOST)

    def test_a_symbol_named_by_one_word_of_the_query(self) -> None:
        # "Concurrency Task": Meilisearch ranks the articles holding both words first, while
        # the query names the Task struct
        article = symbol_doc("documentation/Swift-Book/LanguageGuide/Concurrency.md", "Concurrency",
                             "Swift-Book", kind="article", rank=0.99)
        task = symbol_doc("documentation/Swift/task.md", "Task", "Swift", kind="struct", rank=0.9)
        tasks = symbol_doc("documentation/Swift/taskgroup.md", "TaskGroup", "Swift", kind="struct", rank=0.95)
        self.use_index([dict(doc, content="Concurrency Task") for doc in (article, tasks, task)])
        result = search_apple_docs("Concurrency Task", summary_mode=True)
        self.assertEqual(result_titles(result), ["Task", "Concurrency", "TaskGroup"])
        self.assertIn("## 1. Task (89%)", result)
        score = apple_docs_mcp.calculate_relevance_score
        boosted = {"title": "Task", "api_name": "Task", "kind": "struct", "_rankingScore": 1.0}
        self.assertEqual(score(boosted, "async Task"), 0.9)
        # Not an article (its api_name is its title), not a word without a capital (a
        # lowercase word names properties of hundreds of types), not a one-word query (the
        # title boosts decide it), and only the name as typed. (Its title holds one of the
        # two words: title_words_boost's half.)
        half = round(0.8 + apple_docs_mcp.TITLE_WORDS_BOOST / 2, 6)
        self.assertEqual(score(dict(boosted, kind="article"), "async Task"), half)
        # Nor an API collection or sample code (kinded by their **Role** line), while a
        # framework (module) keeps it
        self.assertEqual(score(dict(boosted, kind="collection"), "async Task"), half)
        self.assertEqual(score(dict(boosted, kind="sample-code"), "async Task"), half)
        self.assertEqual(score(dict(boosted, kind="module"), "async Task"), 0.9)
        self.assertEqual(score(dict(boosted, api_name="task", title="task"), "async task"), half)
        self.assertEqual(score(dict(boosted, title="Task.init"), "Task"), 0.8)
        self.assertEqual(score(boosted, "async TASK"), half)
        # A title boost isn't added to
        self.assertEqual(score(dict(boosted, framework="Swift"), "Swift Task"), 1.0)
        # A capital that may only start the sentence names no symbol ("Color picker in
        # SwiftUI" asks for ColorPicker, not Color), unless another capital follows it or
        # the query is no sentence ("Color SwiftUI", "Button SwiftUI": every word a name)
        color = {"title": "Color", "api_name": "Color", "kind": "struct", "_rankingScore": 1.0}
        self.assertEqual(score(color, "Color picker in SwiftUI"), 0.8)
        self.assertEqual(score(color, "Color picker", "Color picker?"), half)
        self.assertEqual(score(color, "SwiftUI Color picker"), 0.9)
        self.assertEqual(score(color, "Color SwiftUI"), 0.9)
        self.assertEqual(score(dict(boosted, title="Error", api_name="Error"), "Error handling Swift"), 0.8)
        self.assertEqual(score(boosted, "Task async"), half)
        view = {"title": "NavigationView", "api_name": "NavigationView", "kind": "struct", "_rankingScore": 1.0}
        self.assertEqual(score(view, "NavigationView navigationBarTitle"), 0.9)
        self.assertEqual(score(dict(view, api_name="URLSession", title="URLSession"), "URLSession delegate"), 0.9)

    def test_a_threshold_above_every_result_names_the_closest(self) -> None:
        self.use_index([dict(symbol_doc("documentation/UIKit/one.md", "First", rank=0.2), content="documentation one")])
        self.assertEqual(search_apple_docs("documentation one", relevance_threshold=0.3),
                         "No results above relevance threshold 0.3. The closest below it:\n   - First (16%): `documentation/UIKit/one.md`")

    def test_relevance_threshold_applies_to_the_new_score(self) -> None:
        self.use_index([symbol_doc("documentation/A/a.md", "Text", rank=1.0),
                        symbol_doc("documentation/A/b.md", "Text views", rank=0.5)])
        result = search_apple_docs("Text", summary_mode=True, relevance_threshold=0.9)
        self.assertEqual(result_titles(result), ["Text"])
        self.assertIn("(100%)", result)


class TestQuestionQueries(ToolTestCase):
    """A question is searched without its question and function words."""

    def test_question_terms(self) -> None:
        terms = apple_docs_mcp.question_terms
        self.assertEqual(terms("What is NavigationStack?", "What is NavigationStack"), "NavigationStack")
        self.assertEqual(terms("How do I present a sheet in SwiftUI?", "How do I present a sheet in SwiftUI"),
                         "present sheet SwiftUI")
        self.assertEqual(terms("What’s new in SwiftUI?", "What’s new in SwiftUI"), "new SwiftUI")
        # Without a question mark: a question word first, and another of the words
        self.assertEqual(terms("what is a LanguageModelSession", "what is a LanguageModelSession"),
                         "LanguageModelSession")
        self.assertEqual(terms("how do I present a sheet", "how do I present a sheet"), "present sheet")
        # ...so a title that starts with a question word is searched as it is
        for title in ("What’s New", "Whose Test Constants", "How SwiftUI works"):
            self.assertEqual(terms(title, title), title)
        # Swift keywords in a plain query stay
        for query in ("is operator", "do catch", "for in loop", "where clause", "if let"):
            self.assertEqual(terms(query, query), query)
        # A one-word query, and a question of only such words, are searched as they are
        self.assertEqual(terms("What?", "What?"), "What?")
        self.assertEqual(terms("What is it?", "What is it"), "What is it")

    def test_a_comparison_is_searched_without_its_vs(self) -> None:
        terms = apple_docs_mcp.question_terms
        for query, searched in (("opaque types some vs any", "opaque types some any"),
                                ("@StateObject vs @Observable migration", "@StateObject @Observable migration"),
                                ("UIView versus CALayer", "UIView CALayer"), ("UIView vs. CALayer", "UIView CALayer")):
            self.assertEqual(terms(query, query), searched, query)
        # "VS Code" is a name: only the lower case "vs" is a comparison, with two other words left
        for query in ("Swift VS Code extension", "UIView Vs CALayer", "UIView vs", "vs versus", "vs"):
            self.assertEqual(terms(query, query), query, query)

    def test_a_selector_or_key_path_is_searched_by_its_name(self) -> None:
        terms = apple_docs_mcp.question_terms
        for query, searched in (("#selector(UIView.layoutSubviews)", "UIView.layoutSubviews"),
                                ("#selector(getter: UIView.frame)", "UIView.frame"),
                                ("#keyPath(Person.name)", "Person.name"),
                                ("#selector(setValue(_:forKey:))", "setValue(_:forKey:)")):
            self.assertEqual(terms(query, query), searched, query)

    def test_search_sends_the_subject(self) -> None:
        index = self.use_index([symbol_doc("documentation/SwiftUI/navigationstack.md", "NavigationStack",
                                           "SwiftUI", kind="struct"),
                                symbol_doc("documentation/Updates/new.md", "What’s New", "Updates", kind="article")])
        result = search_apple_docs("What is NavigationStack?", summary_mode=True)
        self.assertEqual(index.searches[0]["q"], "NavigationStack")
        self.assertIn("Search Results: What is NavigationStack?", result)
        self.assertEqual(result_titles(result), ["NavigationStack"])
        search_apple_docs("What’s New", summary_mode=True)
        self.assertEqual(name_searches(index)[-1]["q"], "What’s New")


class TestSpelledNames(ToolTestCase):
    """A query of two or more words also finds the type or framework whose name they spell."""

    def test_a_name_typed_as_words_finds_its_page(self) -> None:
        # Meilisearch keeps VisionEntitlementServices as one word, which the words match
        # only as typos: the pages holding the words apart came first
        entitlements = symbol_doc("documentation/BundleResources/entitlements.md", "Entitlements",
                                  "BundleResources", kind="article", rank=0.95)
        wwdc = symbol_doc("documentation/Updates/wwdc2025.md", "WWDC25", "Updates", kind="article", rank=0.94)
        framework = symbol_doc("documentation/visionentitlementservices/visionentitlementservices.md",
                               "VisionEntitlementServices", "visionentitlementservices", kind="module")
        index = self.use_index([dict(doc, content="vision entitlement services") for doc in (entitlements, wwdc)]
                               + [framework])
        result = search_apple_docs("vision entitlement services", summary_mode=True)
        self.assertEqual(result_titles(result), ["VisionEntitlementServices", "Entitlements", "WWDC25"])
        self.assertIn("## 1. VisionEntitlementServices (100%)", result)
        name = name_searches(index)[1]
        self.assertEqual((name["q"], name["filter"], name["limit"], name["distinct"], name["showRankingScore"]),
                         ("visionentitlementservices", 'api_name = "visionentitlementservices"',
                          apple_docs_mcp.SYMBOL_CANDIDATES, "file_path", True))
        # The top matches weren't cut, so they held every match: the total says nothing more
        self.assertIn("Showing 1-3 of 3 results\n", result)

    def test_the_named_page_replaces_its_top_match(self) -> None:
        # Within the top matches too, the named page scores as the name's own search scores it
        framework = symbol_doc("documentation/visionentitlementservices/visionentitlementservices.md",
                               "VisionEntitlementServices", "visionentitlementservices", kind="module")
        entitlements = symbol_doc("documentation/BundleResources/entitlements.md", "Entitlements",
                                  "BundleResources", kind="article", rank=0.95)
        self.use_index([dict(doc, content="vision entitlement services") for doc in (entitlements, framework)])
        result = search_apple_docs("vision entitlement services", summary_mode=True)
        self.assertEqual(result_titles(result), ["VisionEntitlementServices", "Entitlements"])
        self.assertIn("## 1. VisionEntitlementServices (100%)", result)
        self.assertIn("Showing 1-2 of 2 results\n", result)

    def test_a_named_page_past_the_top_matches_says_so(self) -> None:
        articles = [dict(symbol_doc(f"documentation/SwiftUI/article{i}.md", f"Article {i}", "SwiftUI",
                                    kind="article", rank=0.9), content="async image") for i in range(100)]
        image = symbol_doc("documentation/SwiftUI/asyncimage.md", "AsyncImage", "SwiftUI", kind="struct")
        self.use_index(articles + [image])
        result = search_apple_docs("async image", summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["AsyncImage", "Article 0"])
        self.assertIn("Showing 1-10 of 101 results (ranked from the top 100 matches and the pages named "
                      "'asyncimage')\n", result)
        # The threshold applies to its relevance as to any other
        self.assertEqual(result_titles(search_apple_docs("async image", summary_mode=True, relevance_threshold=0.9)),
                         ["AsyncImage"])

    def test_a_page_titled_with_the_query_comes_first(self) -> None:
        # "text field": AppKit's "Text Field" is titled with the query itself, then SwiftUI's
        # TextField, which the words spell, then every other page
        title = symbol_doc("documentation/AppKit/text-field.md", "Text Field", "AppKit", kind="article")
        article = symbol_doc("documentation/SwiftUI/text-fields-in-forms.md", "Text fields in forms", "SwiftUI",
                             kind="article", rank=0.99)
        field = symbol_doc("documentation/SwiftUI/textfield.md", "TextField", "SwiftUI", kind="struct")
        self.use_index([dict(doc, content="text field") for doc in (article, title)] + [field])
        result = search_apple_docs("text field", summary_mode=True)
        self.assertEqual(result_titles(result), ["Text Field", "TextField", "Text fields in forms"])
        self.assertIn("## 1. Text Field (100%)", result)
        self.assertIn("## 2. TextField (95%)", result)

    def test_only_a_types_or_frameworks_name(self) -> None:
        # Members are named with everyday phrases ("table view" spells the tableView
        # properties and methods of hundreds of types), and a nested type's title is its
        # qualified name: only a title with a capital first and no whitespace that is the
        # whole name is kept
        article = dict(symbol_doc("documentation/UIKit/table-views.md", "Table views", kind="article", rank=0.9),
                       content="table view keyboard dismiss mode")
        members = [symbol_doc("documentation/UIKit/uitableviewcontroller/tableview.md", "tableView",
                              kind="property"),
                   symbol_doc("documentation/UIKit/uitableviewdelegate/tableview-didselectrowat.md",
                              "tableView(_:didSelectRowAt:)", kind="method"),
                   symbol_doc("documentation/UIKit/uiscrollview/keyboarddismissmode.md",
                              "UIScrollView.KeyboardDismissMode", kind="enum", api_name="KeyboardDismissMode")]
        index = self.use_index([article] + members)
        self.assertEqual(result_titles(search_apple_docs("table view", summary_mode=True)), ["Table views"])
        self.assertEqual(name_searches(index)[1]["q"], "tableview")
        self.assertEqual(result_titles(search_apple_docs("keyboard dismiss mode", summary_mode=True)),
                         ["Table views"])

    def test_the_words_left_of_a_question_and_the_filters(self) -> None:
        data = symbol_doc("documentation/SwiftData/swiftdata.md", "SwiftData", "SwiftData", kind="module")
        article = dict(symbol_doc("documentation/SwiftData/adding-and-editing.md", "Adding and editing", "SwiftData",
                                  kind="article", rank=0.99), content="Swift Data")
        index = self.use_index([article, data])
        result = search_apple_docs("What is Swift Data?", summary_mode=True)
        # (Then the types it spells without a prefix, and the module page of the framework it
        # names: NamedPages.join_unprefixed, join_module)
        self.assertEqual([s["q"] for s in name_searches(index)], ["Swift Data", "SwiftData", "", ""])
        self.assertEqual(result_titles(result), ["SwiftData", "Adding and editing"])
        # The search's filters apply to the name's too
        index.searches.clear()
        search_apple_docs("swift data", framework="SwiftData", platform="ios", summary_mode=True)
        self.assertEqual(name_searches(index)[1]["filter"],
                         'framework = "SwiftData" AND (platforms = "ios" OR platforms IS EMPTY) AND api_name = "swiftdata"')

    def test_only_a_query_of_plain_words_spells_a_name(self) -> None:
        index = self.use_index([symbol_doc("documentation/SwiftUI/state.md", "State", "SwiftUI", kind="struct"),
                                symbol_doc("documentation/UIKit/uiview.md", "UIView")])
        # One word, a pattern, and words with other characters spell no name
        for query in ("State", "UI*View", "@State property wrapper", "mlx.core.array", "swift-data model"):
            index.searches.clear()
            search_apple_docs(query, summary_mode=True)
            self.assertFalse([s for s in index.searches if s.get("filter") == f'api_name = "{s["q"]}"'], query)
        spell = apple_docs_mcp.spelled_name
        self.assertEqual(spell("vision entitlement services"), "visionentitlementservices")
        self.assertEqual(spell("Swift Data"), "SwiftData")
        self.assertEqual(spell("in app purchase"), "inapppurchase")
        for query in ("AsyncImage", "@State wrapper", "mlx.core array", ""):
            self.assertEqual(spell(query), "", query)
        spells = apple_docs_mcp.spells_title
        self.assertTrue(spells("AsyncImage", "asyncimage"))
        for title in ("asyncImage", "Async Image", "SwiftUI.AsyncImage", "AsyncImagePhase"):
            self.assertFalse(spells(title, "asyncimage"), title)


class TestTokenBudget(ToolTestCase):
    """A reply stays within token_budget: its whole text is counted, with room for the
    "Showing" line and the longest footer, which are written after the results."""

    def test_a_long_spelled_name_stays_within_the_budget(self) -> None:
        # The total names the name the query's words spell, which can be ~250 characters
        words = [f"word{i:02d}abcdefg" for i in range(17)]
        query = " ".join(words)
        name = "".join(word.capitalize() for word in words)
        truncated = False
        for body in [*range(10, 2000, 61), 6000]:
            for budget in (1000, 1500):
                docs = [dict(symbol_doc(f"documentation/Foundation/thing{i}.md", f"Thing {i}", "Foundation",
                                        kind="article", rank=0.5), content=f"{query} " + "x" * body)
                        for i in range(120)]
                docs.append(dict(symbol_doc(f"documentation/Foundation/{name.lower()}.md", name, "Foundation",
                                            kind="struct"), content="x" * body))
                self.use_index(docs)
                result = search_apple_docs(query, limit=20, token_budget=budget)
                self.assertIn(f" and the pages named '{''.join(words)}')\n", result)
                self.assertLessEqual(estimate_tokens(result), budget, (body, budget))
                truncated = truncated or "[Truncated to fit token_budget" in result
        self.assertTrue(truncated)  # a result longer than the budget was cut to it

    def test_twenty_short_results_stay_within_the_budget(self) -> None:
        # The newline joining each result, and the fraction each estimate floored away,
        # used to go uncounted: up to ~1 token a result
        reached = every = False
        for budget in (1080, 1100, 1120, 1140):
            for body in range(1, 60):
                self.use_index([dict(symbol_doc(f"documentation/Foundation/thing{i}.md", f"Thing {i}", "Foundation",
                                                kind="article", rank=0.5), content="data " + "x" * body)
                                for i in range(30)])
                result = search_apple_docs("data", limit=20, token_budget=budget)
                self.assertLessEqual(estimate_tokens(result), budget, (body, budget))
                reached = reached or "\nToken budget reached. " in result
                every = every or "Showing 1-20 of 30 results\n" in result
        self.assertTrue(reached and every)


class TestWildcards(ToolTestCase):
    """A pattern with a literal prefix is matched against every name starting with it."""

    NAMES = ["UIView", "UIViewController", "UINavigationController", "UITableViewController",
             "UIAlertController", "UIButton"]

    def uikit(self) -> List[Dict[str, Any]]:
        return [symbol_doc(f"documentation/UIKit/{name.lower()}.md", name, platforms=["iOS"]) for name in self.NAMES] + \
            [symbol_doc("documentation/AppKit/nsviewcontroller.md", "NSViewController", "AppKit", platforms=["macOS"])]

    def test_infix_pattern_lists_names_by_prefix(self) -> None:
        index = self.use_index(self.uikit())
        result = search_apple_docs("UI*Controller", summary_mode=True)
        self.assertEqual(index.fetches[0]["filter"], 'api_name STARTS WITH "UI"')
        self.assertEqual(index.fetches[0]["limit"], apple_docs_mcp.WILDCARD_NAME_LIMIT)
        # Closest fit first: the pattern's 12 literal characters make up most of the shortest name
        self.assertEqual(result_titles(result), ["UIViewController", "UIAlertController",
                                                 "UITableViewController", "UINavigationController"])
        self.assertIn("## 1. UIViewController (75%)", result)
        self.assertIn("Showing 1-4 of 4 results\n", result)
        # A listed name's result shows what a search hit shows, fetched by its path
        self.assertIn("Framework: UIKit | Type: class\nPath: `documentation/UIKit/uiviewcontroller.md`\n"
                      "[View on Apple Developer](https://developer.apple.com/documentation/UIKit/"
                      "uiviewcontroller.md)\n\nAbout UIViewController.", result)
        details = index.searches[-1]
        self.assertEqual(details["q"], "")
        self.assertIn('file_path IN ["documentation/UIKit/uiviewcontroller.md", ', details["filter"])

    def test_a_pattern_written_with_a_sigil(self) -> None:
        # '@State*': the names starting with State, of the kinds '@' can name
        docs = [symbol_doc("documentation/SwiftUI/state.md", "State", "SwiftUI", kind="struct"),
                symbol_doc("documentation/SwiftUI/stateobject.md", "StateObject", "SwiftUI", kind="struct"),
                symbol_doc("documentation/AppKit/nsview/state.md", "state", "AppKit", kind="property"),
                symbol_doc("documentation/SwiftUI/preview(_,body).md", "Preview(_:body:)", "SwiftUI", kind="macro",
                           api_name="Preview"),
                symbol_doc("documentation/DeveloperToolsSupport/preview.md", "Preview", "DeveloperToolsSupport",
                           kind="struct")]
        index = self.use_index([dict(doc, content="State Preview") for doc in docs])
        result = search_apple_docs("@State*", summary_mode=True)
        self.assertEqual(result_titles(result), ["State", "StateObject"])
        self.assertEqual(index.fetches[0]["filter"],
                         f'kind IN ["class", "struct", "enum", "actor", "typealias", "macro"] AND '
                         'api_name STARTS WITH "State"')
        self.assertIn("Search Results: @State*", result)
        # '#Name?': a macro only
        self.assertEqual(result_titles(search_apple_docs("#Preview*", summary_mode=True)), ["Preview(_:body:)"])

    def test_prefix_pattern_ranks_the_exact_name_first(self) -> None:
        self.use_index(self.uikit())
        result = search_apple_docs("UIView*", summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["UIView", "UIViewController"])
        self.assertIn("## 2. UIViewController (37%)", result)

    def test_names_in_the_patterns_case_come_first(self) -> None:
        uid = symbol_doc("documentation/Kit/thing/uid.md", "uid", "Kit", kind="property")
        self.use_index(self.uikit() + [uid, symbol_doc("documentation/UIKit/uikey.md", "UIKey")])
        titles = result_titles(search_apple_docs("UI*", summary_mode=True))
        # The shortest names first, but the one in another case after every name in the pattern's
        self.assertEqual(titles[:3], ["UIKey", "UIView", "UIButton"])
        self.assertEqual(titles[-1], "uid")
        # A pattern all in lower case says nothing about case: the closest fit first, in
        # any case (uid is shortest), and UIKey before uikitextension, which a lowercase
        # name preference would put first
        extension = symbol_doc("documentation/Kit/thing/uikitextension.md", "uikitextension", "Kit", kind="property")
        self.use_index(self.uikit() + [uid, extension, symbol_doc("documentation/UIKit/uikey.md", "UIKey")])
        lower = result_titles(search_apple_docs("ui*", summary_mode=True))
        self.assertEqual(lower[:5], ["uid", "UIKey", "UIView", "UIButton", "uikitextension"])
        # The case orders the names but leaves their relevance alone: a name fits a pattern
        # in another case as closely, and a threshold keeps it
        for pattern in ("UIView*", "uiview*", "uiView*"):
            result = search_apple_docs(pattern, summary_mode=True, relevance_threshold=0.9)
            self.assertEqual(result_titles(result), ["UIView"])
            self.assertIn("## 1. UIView (100%)", result)

    def test_filters_apply_to_the_listed_names(self) -> None:
        index = self.use_index(self.uikit())
        result = search_apple_docs("*View*", framework="AppKit", summary_mode=True)
        self.assertEqual(index.fetches, [])  # no literal prefix: only the top matches are filtered
        self.assertEqual(result_titles(result), ["NSViewController"])
        search_apple_docs("NS*Controller", framework="AppKit", summary_mode=True)
        self.assertEqual(index.fetches[0]["filter"], 'framework = "AppKit" AND api_name STARTS WITH "NS"')

    def test_too_many_names_says_so(self) -> None:
        self.use_index(self.uikit())
        with patch.object(apple_docs_mcp, "WILDCARD_NAME_LIMIT", 2):
            result = search_apple_docs("UI*", summary_mode=True)
        self.assertIn("(matched against the first 2 of the 6 names starting with 'UI')", result)

    def test_cut_top_matches_say_so_beside_the_listed_names(self) -> None:
        # A nested type is titled by its qualified name but named by its own: only the top
        # matches hold it, and they were cut
        members = [symbol_doc(f"documentation/Combine/publishers/m{i}.md", f"Publishers.M{i}", "Combine",
                              kind="struct", api_name=f"M{i}") for i in range(150)]
        publisher = symbol_doc("documentation/Combine/publisher.md", "Publisher", "Combine", kind="protocol")
        self.use_index(members + [publisher])
        # No name starts with 'Publishers.': only the top matches
        self.assertIn("Showing 1-10 of 100 results (ranked from the top 100 matches)\n",
                      search_apple_docs("Publishers.*", summary_mode=True))
        self.assertIn("Showing 1-10 of 101 results (ranked from the top 100 matches and every name "
                      "starting with 'Pub')\n", search_apple_docs("Pub*", summary_mode=True))
        with patch.object(apple_docs_mcp, "WILDCARD_NAME_LIMIT", 0):
            result = search_apple_docs("Pub*", summary_mode=True)
        self.assertIn("Showing 1-10 of 100 results (ranked from the top 100 matches and the first 0 of the 1 "
                      "names starting with 'Pub')\n", result)

    def test_no_results_tips_fit_the_pattern(self) -> None:
        self.use_index(self.uikit())
        # Every name starting with 'UI' was matched already: the filter or the spelling
        result = search_apple_docs("UI*Controller", platform="macos", summary_mode=True)
        self.assertTrue(result.endswith(
            "Suggestions:\n"
            "   - Check the spelling, or use fewer literal characters (the pattern is matched against the API "
            "names starting with 'UI')\n"
            "   - Try without platform filter"))
        result = search_apple_docs("*Qq", framework="UIKit", summary_mode=True)
        self.assertTrue(result.endswith(
            "Suggestions:\n"
            "   - Try a pattern that starts with 2+ literal characters (e.g., UIView*, UI*Controller)\n"
            "   - Try without framework filter"))
        self.assertTrue(search_apple_docs("Qqq", platform="ios").endswith(
            "   - Use wildcards: Button* or NSTable*\n   - Try without platform filter"))


class TestSummaries(ToolTestCase):
    """summary_mode's overview: its local links as hints, cut never inside one; a page indexed
    without a title is shown by its file name."""

    STACK = "documentation/SwiftUI/navigationstack.md"

    def test_overview_links_become_hints(self) -> None:
        self.use_docs(["documentation/SwiftUI/navigationlink.md"])
        overview = ("A view that displays a root view and enables you to present additional views over the "
                    "root view. Use a [`NavigationLink`](./navigationlink.md) or a [path](./gone.md).")
        self.use_index([dict(symbol_doc(self.STACK, "NavigationStack", "SwiftUI", kind="struct"), overview=overview)])
        result = search_apple_docs("NavigationStack", summary_mode=True)
        self.assertIn("Use a `NavigationLink` (-> expand_result: documentation/SwiftUI/navigationlink.md) or a "
                      "path (-> search: gone).\n", result)
        self.assertNotIn("](./", result)

    def test_the_cut_never_halves_a_hint_or_a_link(self) -> None:
        self.use_docs(["documentation/SwiftUI/navigationlink.md"])
        summary = apple_docs_mcp.summary_text
        hint = "`NavigationLink` (-> expand_result: documentation/SwiftUI/navigationlink.md)"
        # A hint the cut would fall in goes whole
        text = "x" * 380 + " [`NavigationLink`](./navigationlink.md) more."
        self.assertEqual(summary(text, self.STACK), "x" * 380)
        # One that ends before the cut stays
        text = "x" * 200 + " [`NavigationLink`](./navigationlink.md) " + "y" * 300
        self.assertEqual(summary(text, self.STACK), "x" * 200 + " " + hint + " " + "y" * (400 - 202 - len(hint)))
        # A link with a URL, or an image, the cut would fall in goes whole
        for link in ("[Apple](https://developer.apple.com/documentation/swiftui/view/frame(width:height:))",
                     "![Diagram](https://h.test/diagram.png)"):
            self.assertEqual(summary("x" * 390 + " " + link + " end", self.STACK), "x" * 390)
        # A link the indexer's 500-character cut left unclosed never shows; brackets that open
        # no link stay (a range, a command's options)
        self.assertEqual(summary("Short text, see [`NavigationLink`](./navigati", self.STACK), "Short text, see")
        for text in ("Drawn from [min, max) for floats, and [min, max] for integers.",
                     "swift package add-setting [--manifest-cache=<manifest-cache>] [--disable",
                     "In the range `[0.0, 15.0/16.0)`. The origin `(0,0)` is at the top-left."):
            self.assertEqual(summary(text, self.STACK), text)
        # Under the limit: whole, its links as hints
        self.assertEqual(summary("See [`NavigationLink`](./navigationlink.md).", self.STACK), f"See {hint}.")

    def test_a_page_indexed_without_a_title_shows_its_file_name(self) -> None:
        readme = dict(symbol_doc("documentation/MLX/mlx-lm/README.md", "", "MLX", kind="article",
                                 api_name="README"), content="MLX LM is a Python package.")
        self.use_index([readme])
        self.assertEqual(result_titles(search_apple_docs("MLX LM", summary_mode=True)), ["README"])
        self.assertEqual(expand_result(readme["file_path"], sections=["overview"]).splitlines()[0], "# README")


class TestPlatformFilter(ToolTestCase):
    """A platform filter keeps the pages that list no platforms (the Swift book, docs.swift.org)."""

    def test_pages_without_platforms_pass_a_platform_filter(self) -> None:
        book = symbol_doc("documentation/Swift-Book/concurrency.md", "Concurrency", "Swift-Book", kind="article",
                          platforms=[])
        ios = symbol_doc("documentation/SwiftUI/concurrent.md", "Concurrent", "SwiftUI", kind="struct",
                         platforms=["iOS", "macOS"])
        mac = symbol_doc("documentation/AppKit/concurrency.md", "Concurrency", "AppKit", kind="class",
                         platforms=["macOS"])
        index = self.use_index([book, ios, mac])

        def paths(query: str) -> List[str]:
            result = search_apple_docs(query, platform="iOS", summary_mode=True)
            return sorted(re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE))

        # The macOS-only page is filtered out, a page of no platforms isn't; in a wildcard too
        self.assertEqual(paths("Concurrency"), [book["file_path"]])
        self.assertEqual(index.searches[0]["filter"], '(platforms = "ios" OR platforms IS EMPTY)')
        self.assertEqual(paths("Concur*"), sorted([book["file_path"], ios["file_path"]]))
        self.assertEqual(index.fetches[-1]["filter"],
                         '(platforms = "ios" OR platforms IS EMPTY) AND api_name STARTS WITH "Concur"')


class TestLongPageDisplay(ToolTestCase):
    """A default (full) reply shows a page over 12 KB from its section that best matches the query."""

    @staticmethod
    def long_page(file_path: str, **fields: Any) -> Dict[str, Any]:
        sections = [f"## Section {i}\n\n" + f"filler{i} text. " * 150 for i in range(10)]
        sections[7] = "## Gesture handling\n\nThe pinch recognizer reports its scale. " + "more. " * 100
        return dict(symbol_doc(file_path, "Gestures", "UIKit", kind="article"),
                    content="# Gestures\n\nIntro.\n\n" + "\n\n".join(sections), **fields)

    def test_the_section_that_matches_is_shown_with_the_name_expand_result_reads_it_by(self) -> None:
        page = self.long_page("documentation/UIKit/gestures.md")
        self.assertGreater(len(page["content"].encode()), 12000)
        self.use_index([page])

        result = search_apple_docs("pinch recognizer")

        # The window holding the match (sections 6 to 9) is shown from its start
        self.assertIn('\n\n[Section 4 of 5 of this page: Section 6 (expand_result sections=["section_6"]); '
                      "expand_result has the whole page]\n\n## Section 6\n", result)
        self.assertIn("The pinch recognizer", result)
        self.assertNotIn("Intro.", result)
        self.assertLessEqual(len(result), 7000)
        # The section's name is the one expand_result takes
        self.assertIn("filler6", expand_result(page["file_path"], sections=["section_6"]))

    def test_a_wildcard_result_is_windowed_too(self) -> None:
        page = dict(self.long_page("documentation/UIKit/pinchgestures.md"), title="PinchGestures",
                    api_name="PinchGestures")
        self.use_index([page])
        # The pattern's words are the query: only the section on the pinch recognizer holds "pinch"
        result = search_apple_docs("Pinch*")
        self.assertIn("[Section 4 of 5 of this page: Section 6", result)
        self.assertNotIn("Intro.", result)

    def test_the_note_names_the_heading_and_gives_a_sections_key_only_for_a_unique_one(self) -> None:
        # A heading that occurs twice would read the earlier section: no key. A part's first window
        # starts with its own heading, which is named like any other
        page = self.long_page("documentation/UIKit/gestures.md", chunk_index=1, total_chunks=2)
        page["content"] = page["content"].replace("# Gestures\n\nIntro.", "## Introduction\n\nIntro.")
        self.use_index([page])
        self.assertIn('[Section 1 of 5 of this part: Introduction (expand_result sections=["introduction"]);',
                      search_apple_docs("intro"))
        page["content"] = page["content"].replace("## Section 8\n", "## Introduction\n")
        self.assertIn("[Section 1 of 5 of this part: Introduction; expand_result has the whole page]",
                      search_apple_docs("intro"))

    def test_a_page_of_up_to_12_kb_and_summary_mode_show_as_before(self) -> None:
        short = self.long_page("documentation/UIKit/gestures.md")
        short["content"] = "# Gestures\n\nThe pinch recognizer.\n\n" + short["content"][:11000].rstrip()
        self.use_index([short])
        result = search_apple_docs("pinch recognizer")
        self.assertIn("\n\n" + short["content"] + "\n", result)
        self.assertNotIn("[Section", result)
        long = self.long_page("documentation/UIKit/gestures.md")
        self.use_index([long])
        self.assertNotIn("[Section", search_apple_docs("pinch recognizer", summary_mode=True))

    def test_a_part_of_a_page_counts_its_own_sections(self) -> None:
        part = self.long_page("documentation/UIKit/gestures.md", chunk_index=2, total_chunks=3)
        self.use_index([part])
        result = search_apple_docs("pinch recognizer")
        self.assertIn("| Part 3 of 3", result)
        self.assertIn("[Section 4 of 5 of this part: Section 6", result)


class TestPlatformDeprecation(ToolTestCase):
    """With a platform, a page is deprecated only where its own entry is marked."""

    def test_the_label_follows_the_platforms_entry(self) -> None:
        def page(name: str, availability: str, deprecated: bool = True, **fields: Any) -> Dict[str, Any]:
            return dict(symbol_doc(f"documentation/Foundation/{name.lower()}.md", name, "Foundation", kind="method"),
                        availability=availability, deprecated=deprecated, **fields)

        mac_only = page("legacyStore", "iOS 13.0+; macOS 10.15+ (deprecated 12.0)")
        on_ios = page("legacyView", "iOS 8.0+ (deprecated 15.0); visionOS 1.0+", deprecated=False)
        swift = page("legacyFlat", "iOS 8.0+; macOS 10.10+; Swift (deprecated 4.1)",
                     deprecation="Use compactMap(_:).")
        blanket = page("legacyBlanket", "iOS 8.0+; macOS 10.10+", deprecation="Use something else.")
        self.use_index([mac_only, on_ios, swift, blanket])

        def labels(platform: str) -> Dict[str, str]:
            result = search_apple_docs("legacy", platform=platform, summary_mode=True)
            return {re.search(r"Path: `[^`]*/(\w+)\.md`", block).group(1): "Deprecated" in block.split("Path:")[0]
                    for block in result.split("\n---\n") if "Path:" in block}

        self.assertEqual(labels("ios"), {"legacystore": False, "legacyview": True, "legacyflat": True, "legacyblanket": True})
        self.assertEqual(labels("macos"), {"legacystore": True, "legacyview": False, "legacyflat": True, "legacyblanket": True})
        # The Swift entry stays in the Availability line with the platform's
        self.assertIn("Availability: iOS 8.0+; Swift (deprecated 4.1)",
                      search_apple_docs("legacyFlat", platform="ios", summary_mode=True))


class TestNoResults(ToolTestCase):
    """A filter nothing can match says why: a framework the index doesn't have (with close
    names and list_frameworks), a platform that isn't one (with the platforms)."""

    def test_an_unknown_framework_points_to_list_frameworks(self) -> None:
        self.use_index([symbol_doc("documentation/SwiftUI/button.md", "Button", "SwiftUI", kind="struct"),
                        symbol_doc("documentation/UIKit/uibutton.md", "UIButton")])
        result = search_apple_docs("Button", framework="SwiftUl", summary_mode=True)
        self.assertIn("'SwiftUl' is not a framework in the index: did you mean 'SwiftUI'? Results from every framework:", result)
        self.assertEqual(result_titles(result), ["Button", "UIButton"])
        result = search_apple_docs("Qqq", framework="SwiftUl", summary_mode=True)
        self.assertTrue(result.startswith("No results found for 'Qqq'\n   Framework: SwiftUl\n"))
        self.assertTrue(result.endswith(
            "   - 'SwiftUl' is not a framework in the index: did you mean 'SwiftUI'?\n"
            "   - list_frameworks lists every framework's name (its query filters them)"))
        result = search_apple_docs("Qqq", framework="NoSuchFrameworkXYZ", summary_mode=True)
        self.assertIn("   - 'NoSuchFrameworkXYZ' is not a framework in the index\n"
                      "   - list_frameworks lists every framework's name", result)
        # A framework the index has, with no match: only the plain tip
        result = search_apple_docs("Qqq", framework="swiftui", summary_mode=True)
        self.assertNotIn("list_frameworks", result)
        self.assertTrue(result.endswith("   - Try without framework filter"))

    def test_an_invalid_platform_names_the_platforms(self) -> None:
        index = self.use_index([symbol_doc("documentation/SwiftUI/button.md", "Button", "SwiftUI", kind="struct",
                                           platforms=ALL_PLATFORMS)])
        result = search_apple_docs("Button", platform="android", summary_mode=True)
        self.assertTrue(result.startswith("No results found for 'Button'\n   Platform: android\n"))
        self.assertTrue(result.endswith("   - 'android' is not a platform: use one of ios, ipados, mac catalyst, "
                                        "macos, tvos, visionos, watchos, or all"))
        self.assertEqual(index.searches, [])
        # Every platform a page can have is filtered on, in any case
        for platform in ALL_PLATFORMS + ["IOS", "mac catalyst"]:
            search_apple_docs("Button", platform=platform, summary_mode=True)
            self.assertEqual(name_searches(index)[-1]["filter"],
                             f'(platforms = "{platform.lower()}" OR platforms IS EMPTY)', platform)


class TestSymbolLookup(ToolTestCase):
    """expand_result's symbol lookup chooses among exact-name types, exact-name pages and the top matches."""

    def test_candidates_come_from_three_searches(self) -> None:
        index = self.use_index([symbol_doc("documentation/Foundation/data.md", "Data", "Foundation", kind="struct")])
        apple_docs_mcp.symbol_candidates("Data", "Foundation")
        filters = [s.get("filter") for s in name_searches(index)]
        kinds = ", ".join(f'"{k}"' for k in apple_docs_mcp.TYPE_KINDS)
        self.assertEqual(filters, [f'framework = "Foundation" AND api_name = "Data" AND kind IN [{kinds}]',
                                   'framework = "Foundation" AND api_name = "Data"',
                                   'framework = "Foundation"'])
        for search in name_searches(index):
            self.assertEqual((search["limit"], search["distinct"]), (apple_docs_mcp.SYMBOL_CANDIDATES, "file_path"))
        # Without a framework, the pages named so also give every framework they're in
        index.searches.clear()
        candidates, frameworks = apple_docs_mcp.symbol_candidates("Data")
        self.assertEqual([s.get("facets") for s in index.searches], [None, ["framework"], None])
        self.assertEqual(([c["file_path"] for c in candidates], frameworks),
                         (["documentation/Foundation/data.md"], ["Foundation"]))

    def test_a_name_or_framework_with_a_backslash_is_filtered_on_escaped(self) -> None:
        # Meilisearch v1.60 matches an escaped backslash in a search filter literally (v1.49's
        # search failed on one), so such a value is filtered on like any other
        index = self.use_index([symbol_doc("documentation/Foundation/data.md", "Data", "Foundation", kind="struct"),
                                symbol_doc("documentation/Foundation/key.md", "key\\", "Foundation", kind="struct")])
        self.assertTrue(expand_result("key\\").startswith("# key\\\n"))
        self.assertIn('api_name = "key\\\\"', index.searches[0]["filter"])
        # (A framework is named by its letters and digits: 'Foundation\\' would be Foundation)
        self.assertEqual(expand_result("Data", framework="Nowhere\\"),
                         "Symbol 'Data' not found in framework 'Nowhere\\'")
        self.assertIn('framework = "Nowhere\\\\"', index.searches[-1]["filter"])
        self.assertEqual(search_apple_docs("Data", platform="ios\\").splitlines()[0], "No results found for 'Data'")

    def test_a_type_found_past_the_top_matches(self) -> None:
        # Meilisearch ranks every page named "data" alike: the top matches are all properties
        properties = [symbol_doc(f"documentation/AVFAudio/class{i}/data.md", "data", "AVFAudio", kind="property")
                      for i in range(apple_docs_mcp.SYMBOL_CANDIDATES)]
        data = symbol_doc("documentation/Foundation/data.md", "Data", "Foundation", kind="struct")
        index = self.use_index(properties + [data])
        result = expand_result("Data")
        self.assertEqual(index.fetches[-1]["filter"], 'file_path = "documentation/Foundation/data.md"')
        self.assertTrue(result.startswith("# Data\n"))

    def test_pick_prefers_types_then_short_titles_then_short_paths(self) -> None:
        pick = apple_docs_mcp.pick_symbol
        text_property = symbol_doc("documentation/AVFoundation/avcaption/ruby/text.md", "Text", "AVFoundation",
                                   kind="property")
        text_struct = symbol_doc("documentation/SwiftUI/text.md", "Text", "SwiftUI", kind="struct")
        self.assertIs(pick([text_property, text_struct], "Text"), text_struct)
        # Even when nothing else tells them apart: the same title, path within the
        # framework and platforms, the member first among the candidates
        article = symbol_doc("documentation/HIG/settings.md", "Settings", "HIG", kind="article",
                             platforms=ALL_PLATFORMS)
        settings = symbol_doc("documentation/SwiftUI/settings.md", "Settings", "SwiftUI", kind="struct",
                              platforms=ALL_PLATFORMS)
        self.assertIs(pick([article, settings], "Settings"), settings)
        # The simplest overload, even on the longer path
        overload = symbol_doc("documentation/SwiftUI/withanimation-2.md",
                              "withAnimation(_:completionCriteria:_:completion:)", "SwiftUI", kind="function")
        simplest = symbol_doc("documentation/SwiftUI/view/withanimation.md", "withAnimation(_:_:)", "SwiftUI",
                              kind="function")
        self.assertIs(pick([overload, simplest], "withAnimation"), simplest)
        override = symbol_doc("documentation/AppKit/nssplitviewcontroller/viewdidload.md", "viewDidLoad()",
                              "AppKit", kind="method")
        base = symbol_doc("documentation/UIKit/uiviewcontroller/viewdidload.md", "viewDidLoad()", kind="method")
        self.assertIs(pick([override, base], "viewDidLoad"), base)
        # The same path within two frameworks: the page on more platforms, whatever the
        # frameworks' directory names
        appkit = symbol_doc("documentation/AppKit/nsviewcontroller/viewdidload.md", "viewDidLoad()", "AppKit",
                            kind="method", platforms=["macOS"])
        uikit = dict(base, platforms=["iOS", "iPadOS", "Mac Catalyst", "tvOS", "visionOS"])
        self.assertIs(pick([appkit, uikit], "viewDidLoad"), uikit)
        js = symbol_doc("documentation/tvmljs/userdefaults.md", "UserDefaults", "tvmljs", platforms=["tvOS"])
        foundation = symbol_doc("documentation/Foundation/userdefaults.md", "UserDefaults", "Foundation",
                                platforms=ALL_PLATFORMS)
        self.assertIs(pick([js, foundation], "UserDefaults"), foundation)
        # An exact-case title before a case-insensitive one, even a type's
        lower = symbol_doc("documentation/X/list.md", "list", "X", kind="struct")
        exact = symbol_doc("documentation/SwiftUI/list.md", "List", "SwiftUI", kind="property")
        self.assertIs(pick([lower, exact], "List"), exact)
        self.assertIsNone(pick([lower], "Grid"))

    def test_pick_prefers_the_page_more_pages_link_to_over_the_more_general_one(self) -> None:
        pick = apple_docs_mcp.pick_symbol
        # 'init(from:)': the same title and kind, and the shallowest path is a type's own
        own = symbol_doc("documentation/Foundation/date/init(from:).md", "init(from:)", "Foundation", kind="init")
        decodable = dict(symbol_doc("documentation/Swift/decodable/init(from:).md", "init(from:)", "Swift", kind="init"),
                         imp=14005)
        deep = symbol_doc("documentation/Swift/a/b/c/init(from:).md", "init(from:)", "Swift", kind="init")
        self.assertIs(pick([own, deep, decodable], "init(from:)"), decodable)
        # A page without it counts as 0 (an index built before the field), and a title that
        # is shorter still comes first
        self.assertIs(pick([deep, own], "init(from:)"), own)
        short = dict(symbol_doc("documentation/X/a/b/init.md", "init()", "X", kind="init"), imp=0)
        self.assertIs(pick([decodable, short], "init"), short)

    def test_ambiguity_note_names_at_most_8_frameworks(self) -> None:
        others = [symbol_doc(f"documentation/Kit{i}/view.md", "view", f"Kit{i}", kind="property") for i in range(10)]
        self.use_index([symbol_doc("documentation/SwiftUI/view.md", "View", "SwiftUI", kind="protocol")] + others)
        result = expand_result("View")
        named = ", ".join(sorted(f"Kit{i}" for i in range(10))[:8])
        self.assertTrue(result.endswith(f"Note: 'View' also matches pages in {named} and 2 more; showing SwiftUI. "
                                        "Pass framework (e.g. framework=\"Kit0\") to choose another."))

    def test_ambiguity_note_names_frameworks_past_the_candidates(self) -> None:
        # More pages named init than candidates, all from one framework: the note still
        # names the others
        inits = [symbol_doc(f"documentation/ARKit/type{i}/init.md", "init()", "ARKit", kind="init") for i in range(3)]
        inits += [symbol_doc(f"documentation/Kit{i}/type/init.md", "init()", f"Kit{i}", kind="init") for i in range(2)]
        self.use_index(inits)
        with patch.object(apple_docs_mcp, "SYMBOL_CANDIDATES", 2):
            result = expand_result("init")
        self.assertTrue(result.startswith("# init()\n"))
        self.assertTrue(result.endswith("Note: 'init' also matches pages in Kit0, Kit1; showing ARKit. "
                                        "Pass framework (e.g. framework=\"Kit0\") to choose another."))


class TestExpandResult(ToolTestCase):
    """expand_result returns the whole page (every chunk), in parts when it is too long."""

    def test_path_returns_every_chunk_joined_in_order(self) -> None:
        pieces = ["# Concurrency\n\nIntro.\n", "## Tasks\n\nTask text.\n",
                  "## Actors\n\nActor text.\n\n---\n\n*[View on Apple Developer](https://example.com/c)*"]
        chunks = page_documents(PATH, pieces)
        index = self.use_index([chunks[2], chunks[0], chunks[1]])

        self.assertEqual(expand_result(PATH), "\n".join(pieces))
        self.assertEqual(index.searches, [])
        self.assertEqual(index.fetches, [{"filter": f'file_path = "{PATH}"', "fields": EXPAND_FIELDS,
                                          "limit": FILE_CHUNKS_LIMIT}])

    def test_fetches_again_when_a_file_has_more_chunks_than_the_first_fetch(self) -> None:
        pieces = ["# A\n", "## B\n", "## C\n"]
        index = self.use_index(page_documents(PATH, pieces))
        with patch.object(apple_docs_mcp, "FILE_CHUNKS_LIMIT", 2):
            self.assertEqual(expand_result(PATH), "\n".join(pieces))
        self.assertEqual([fetch["limit"] for fetch in index.fetches], [2, 3])

    def test_keeps_one_file_when_the_filter_matches_another_casing(self) -> None:
        upper = page_documents("documentation/X/Foo.md", ["# Foo\n", "## Upper\n"])
        lower = page_documents("documentation/X/foo.md", ["# foo lower\n"])
        self.use_index(upper + lower)
        self.assertEqual(expand_result("documentation/X/foo.md"), "# foo lower\n")
        self.assertEqual(expand_result("documentation/X/Foo.md"), "# Foo\n\n## Upper\n")
        # Neither casing asked for: one file's documents, never a mix
        self.assertEqual(expand_result("documentation/X/FOO.md"), "# Foo\n\n## Upper\n")

    def test_page_over_the_cap_comes_in_parts(self) -> None:
        self.use_index(page_documents(PATH, LONG_PIECES))
        self.assertGreater(estimate_tokens("\n".join(LONG_PIECES)), EXPAND_TOKEN_CAP)
        first_two = "\n".join(LONG_PIECES[:2])

        # Each reply holds its part and as many of the next ones as fit
        first = expand_result(PATH)
        self.assertEqual(first, first_two + f"\n\n---\nParts 1-2 of 3 of `{PATH}`: the page is too long "
                         "for one response. For the next part, pass this file_path with part=3.")
        self.assertEqual(expand_result(PATH, part=1),
                         first_two + f"\n\n---\nParts 1-2 of 3 of `{PATH}`. For the next part, pass "
                         "this file_path with part=3.")
        self.assertEqual(expand_result(PATH, part=2),
                         "\n".join(LONG_PIECES[1:]) + f"\n\n---\nParts 2-3 of 3 of `{PATH}` (the end of the page).")
        self.assertEqual(expand_result(PATH, part=3),
                         LONG_PIECES[2] + f"\n\n---\nPart 3 of 3 of `{PATH}` (the end of the page).")
        self.assertEqual(expand_result(PATH, part=4), f"No part 4: `{PATH}` has 3 parts.")
        for part in (1, 2, 3):
            self.assertLessEqual(estimate_tokens(expand_result(PATH, part=part)), EXPAND_TOKEN_CAP)

    def test_reading_the_parts_as_their_notes_say_gives_the_page(self) -> None:
        # Parts of every size, with relative links: each reply holds whole parts, its links
        # made hints as in the whole page, and the replies joined are the page
        sizes = [300, 5000, 9000, 2000, 12000, 30000, 40000, 100, 47000, 800]
        pieces = [f"## Section {i}\n\nSee [Next](section-{i + 1}.md) and "
                  "[Apple](https://developer.apple.com/x).\n\n" + "x" * size + "\n"
                  for i, size in enumerate(sizes)]
        self.use_docs([f"documentation/Swift-Book/section-{i}.md" for i in range(1, 10, 2)])
        self.use_index(page_documents(PATH, pieces))
        page = apple_docs_mcp.transform_internal_links("\n".join(pieces), PATH)
        self.assertGreater(estimate_tokens(page), EXPAND_TOKEN_CAP)
        self.assertIn("Next (-> expand_result: documentation/Swift-Book/section-1.md)", page)
        self.assertIn("Next (-> search: section 2)", page)

        texts: List[str] = []
        notes: List[str] = []
        part = 0
        while True:
            reply = expand_result(PATH, part=part)
            self.assertLessEqual(estimate_tokens(reply), EXPAND_TOKEN_CAP + 60)
            text, note = reply.split("\n\n---\n")
            self.assertNotRegex(text, r"\]\([^)]*\.md\)")
            texts.append(text)
            notes.append(note.split(" of `")[0])
            follow = re.search(r"part=(\d+)\.$", note)
            if not follow:
                self.assertTrue(note.endswith(f"of 10 of `{PATH}` (the end of the page)."))
                break
            part = int(follow.group(1))
        self.assertEqual("\n".join(texts), page)
        # Whole parts packed under the cap (~80,000 characters): 3 replies, not 10
        self.assertEqual(notes, ["Parts 1-6 of 10", "Parts 7-8 of 10", "Parts 9-10 of 10"])

    def test_whole_page_links_become_hints(self) -> None:
        # A page in the docs is named by its path, any other by a search
        pieces = ["# Concurrency\n\nSee [Task](../Swift/task.md).\n", "## Actors\n\n[Actor](actor.md)\n"]
        self.use_docs(["documentation/Swift/task.md"])
        self.use_index(page_documents(PATH, pieces))
        self.assertEqual(expand_result(PATH), "# Concurrency\n\nSee Task (-> expand_result: documentation/Swift/"
                         "task.md).\n\n## Actors\n\nActor (-> search: actor)\n")

    def test_part_of_a_page_that_fits(self) -> None:
        pieces = ["# Concurrency\n\nIntro.\n", "## Tasks\n\nTask text.\n"]
        self.use_index(page_documents(PATH, pieces))
        self.assertEqual(expand_result(PATH), "\n".join(pieces))
        self.assertEqual(expand_result(PATH, part=-1), "\n".join(pieces))
        self.assertEqual(expand_result(PATH, part=1),
                         "\n".join(pieces) + f"\n\n---\nParts 1-2 of 2 of `{PATH}` (the end of the page).")
        self.assertEqual(expand_result(PATH, part=2),
                         pieces[1] + f"\n\n---\nPart 2 of 2 of `{PATH}` (the end of the page).")

    def test_part_1_of_a_one_document_page_is_the_page(self) -> None:
        self.use_index(page_documents(PATH, ["# Concurrency\n\nAll of it.\n"]))
        self.assertEqual(expand_result(PATH, part=1), "# Concurrency\n\nAll of it.\n")
        self.assertEqual(expand_result(PATH, part=2), f"No part 2: `{PATH}` has 1 part.")

    def test_oversized_part_is_cut_to_the_cap(self) -> None:
        # An index built before the chunk size held everywhere has longer chunks
        pieces = ["# Lapack\n", "## Functions\n\n```c\n" + "dsyevr_ " * 20000, "## See Also\n"]
        self.use_index(page_documents(PATH, pieces))
        # The part before it doesn't take it in
        self.assertEqual(expand_result(PATH), f"# Lapack\n\n\n---\nPart 1 of 3 of `{PATH}`: the page is too "
                         "long for one response. For the next part, pass this file_path with part=2.")
        result = expand_result(PATH, part=2)
        self.assertLessEqual(estimate_tokens(result), EXPAND_TOKEN_CAP + 60)
        self.assertIn("```\n\n[Truncated: this part is longer than one response allows.]", result)
        self.assertEqual(result.count("```") % 2, 0)
        self.assertTrue(result.endswith(f"Part 2 of 3 of `{PATH}`. For the next part, pass this file_path "
                                        "with part=3."))

    def test_sections_come_from_the_joined_text(self) -> None:
        # A section too long for one chunk continues in the next, with no heading of its own
        pieces = ["# Concurrency\n\n## Overview\n\nOverview text.\n\n## Topics\n\nfirst half\n",
                  "second half\n", "## See Also\n\nelsewhere\n"]
        self.use_index(page_documents(PATH, pieces))
        result = expand_result(PATH, sections=["topics"])
        self.assertEqual(result, "# Concurrency\n\n## Topics\nfirst half\n\nsecond half\n")
        # part pages the full text only
        self.assertEqual(expand_result(PATH, sections=["topics"], part=3), result)

    def test_sections_output_is_capped(self) -> None:
        pieces = ["# Concurrency\n\n## Topics\n\n" + LONG_BODIES[0]] + LONG_BODIES[1:]
        self.use_index(page_documents(PATH, pieces))
        result = expand_result(PATH, sections=["topics"])
        self.assertIn("word1", result)  # the section goes on into the next chunk
        self.assertLessEqual(estimate_tokens(result), EXPAND_TOKEN_CAP + 60)
        self.assertTrue(result.endswith("\n\n[Truncated to fit one response. Read the whole page in parts: "
                                        f"expand_result(file_path=\"{PATH}\", part=1).]\n"))

    def test_sections_keep_their_subsections_and_their_links_become_hints(self) -> None:
        button = "documentation/SwiftUI/button.md"
        page = ("# Button\n\n**Kind**: struct\n\nA control.\n\n## Declaration\n\n"
                "```swift\nstruct Button<Label>\n```\n\n## Mentions\n\n- [Configuring views](configuring-views.md)\n\n#### Overview\n\nCreate a button.\n\n"
                "##### Adding buttons to containers\n\nUse [List](list.md).\n\n#### Return Value\n\nNone.\n\n"
                "## Topics\n\n### Creating a button\n\n- [init(action:label:)](button/init-action-label.md)\n\n"
                "### Styling\n\n- [ButtonStyle](buttonstyle.md)\n\n## See Also\n\n- [Toggle](toggle.md)\n")
        self.use_docs(["documentation/SwiftUI/list.md", "documentation/SwiftUI/buttonstyle.md"])
        self.use_index(page_documents(button, [page], title="Button", framework="SwiftUI", kind="struct"))
        result = expand_result(button, sections=["declaration", "overview", "topics"])
        self.assertEqual(result, "# Button\n\n## Declaration\n```swift\nstruct Button<Label>\n```\n\n"
                         "## Overview\nCreate a button.\n\n##### Adding buttons to containers\n\n"
                         "Use List (-> expand_result: documentation/SwiftUI/list.md).\n\n"
                         "## Topics\n### Creating a button\n\n- init(action:label:) (-> search: button init action "
                         "label)\n\n### Styling\n\n- ButtonStyle (-> expand_result: documentation/SwiftUI/"
                         "buttonstyle.md)\n")

    def test_a_section_the_page_lacks_is_named_with_the_pages_sections(self) -> None:
        button = "documentation/SwiftUI/button.md"
        page = ("# Button\n\nA control.\n\n## Declaration\n\n```swift\n## not a section\nstruct Button\n```\n\n"
                "#### Overview\n\nCreate a button.\n\n## Platform considerations\n\nNone.\n\n"
                "## Topics\n\n### Creating a button\n\n- x\n")
        self.use_index(page_documents(button, [page], title="Button", framework="SwiftUI", kind="struct"))
        self.assertEqual(expand_result(button, sections=["no_such_section"]),
                         f"# Button\n\n---\nNo section 'no_such_section' in `{button}`. Its sections: declaration, "
                         "overview, platform_considerations, topics, creating_a_button.")
        # The sections it has come as before, the missing ones are named after them
        result = expand_result(button, sections=["overview", "Platform considerations", "returns", "see_also"])
        self.assertTrue(result.startswith("# Button\n\n## Overview\nCreate a button.\n\n"
                                          "## Platform considerations\nNone.\n\n---\n"
                                          "No section 'returns', 'see_also' in "), result)
        # A page without sections says so
        self.use_index(page_documents(PATH, ["# Concurrency\n\nJust text.\n"]))
        self.assertEqual(expand_result(PATH, sections=["topics"]).split("---\n")[1],
                         f"No section 'topics' in `{PATH}`. It has no sections: expand_result without sections "
                         "returns it whole.")
        # Over SECTIONS_LISTED, the rest are counted
        many = "# Many\n\n" + "".join(f"## S{i}\n\nText.\n\n" for i in range(apple_docs_mcp.SECTIONS_LISTED + 2))
        self.use_index(page_documents(PATH, [many], title="Many"))
        self.assertTrue(expand_result(PATH, sections=["x"]).endswith(", s29 and 2 more."))

    def test_every_section_the_page_lists_can_be_read(self) -> None:
        path = "documentation/Xcode/build-settings-reference.md"
        page = ("# Settings\n\n## BUILT_PRODUCTS_DIR\n\nThe build folder.\n\n## Server update  \u2014 2026/05/05\n\n"
                "A changelog.\n\n## Overview\n\nText.\n")
        self.use_index(page_documents(path, [page], title="Settings", framework="Xcode"))
        names = apple_docs_mcp.page_sections(page)
        self.assertEqual(names, ["built_products_dir", "server_update_\u2014_2026/05/05", "overview"])
        for name, body in zip(names, ("The build folder.", "A changelog.", "Text.")):
            self.assertIn(body, expand_result(path, sections=[name]))
        # Under the heading as the page writes it, not the name asked for title-cased
        self.assertIn("## BUILT_PRODUCTS_DIR\nThe build folder.", expand_result(path, sections=["built_products_dir"]))

    def test_symbol_lookup_returns_the_whole_page_of_its_best_chunk(self) -> None:
        button = page_documents("documentation/SwiftUI/button.md", ["# Button\n\nA control.\n", "## Topics\n"],
                                title="Button", framework="SwiftUI", kind="struct")
        appkit = page_documents("documentation/AppKit/button.md", ["# Button\n\nAn AppKit one.\n"],
                                title="Button", framework="AppKit", kind="property")
        index = self.use_index([button[1], button[0], appkit[0]])

        result = expand_result("Button")

        self.assertEqual(index.searches[0]["distinct"], "file_path")
        self.assertNotIn("content", index.searches[0]["attributesToRetrieve"])
        # The three candidate searches are one request
        self.assertEqual(len(index.multi_searches), 1)
        self.assertEqual(len(index.multi_searches[0]), 3)
        self.assertEqual(index.fetches[0]["filter"], 'file_path = "documentation/SwiftUI/button.md"')
        self.assertEqual(result, "# Button\n\nA control.\n\n## Topics\n\n\n---\nNote: 'Button' also matches "
                         "pages in AppKit; showing SwiftUI. Pass framework (e.g. framework=\"AppKit\") "
                         "to choose another.")

    def test_symbol_lookup_of_a_long_page_notes_its_part_before_the_framework_note(self) -> None:
        button = page_documents("documentation/SwiftUI/button.md", LONG_PIECES, title="Button",
                                framework="SwiftUI", kind="struct")
        appkit = page_documents("documentation/AppKit/button.md", ["# Button\n"], title="Button",
                                framework="AppKit", kind="property")
        self.use_index(button + appkit)
        result = expand_result("Button")
        self.assertEqual(result, "\n".join(LONG_PIECES[:2]) + "\n\n---\nParts 1-2 of 3 of "
                         "`documentation/SwiftUI/button.md`: the page is too long for one response. For the "
                         "next part, pass this file_path with part=3.\nNote: 'Button' also matches pages in "
                         "AppKit; showing SwiftUI. Pass framework (e.g. framework=\"AppKit\") to choose another.")

    def test_keeps_the_newest_index_run_of_a_file(self) -> None:
        # Between an update's adds and its sweep (or after a run that stopped before it),
        # a changed file has the old run's documents its new ones didn't replace by id
        old, new = "20261016T070000000000Z", "20261019T070000000000Z"
        shrunk = page_documents(PATH, ["# New\n", "## Tasks\n"], index_gen=new) + \
            page_documents(PATH, ["# Old\n", "## Tasks\n", "## Old actors\n"], index_gen=old)[2:]
        self.use_index(shrunk)
        self.assertEqual(expand_result(PATH), "# New\n\n## Tasks\n")
        self.assertEqual(expand_result(PATH, part=3), f"No part 3: `{PATH}` has 2 parts.")

        # One document that became several (other ids), and the reverse
        chunked = page_documents(PATH, ["# Old, whole\n"], index_gen=old) + \
            page_documents(PATH, ["# New\n", "## More\n"], index_gen=new)
        self.use_index(chunked)
        self.assertEqual(expand_result(PATH), "# New\n\n## More\n")
        unchunked = page_documents(PATH, ["# Old\n", "## Gone\n"], index_gen=old) + \
            page_documents(PATH, ["# New, whole\n"], index_gen=new)
        self.use_index(unchunked)
        self.assertEqual(expand_result(PATH, part=1), "# New, whole\n")

        # Documents from an index built before index_gen are older than any stamped ones
        legacy = page_documents(PATH, ["# Legacy\n", "## A\n", "## B\n"]) + \
            page_documents(PATH, ["# New\n"], index_gen=new)
        self.use_index(legacy)
        self.assertEqual(expand_result(PATH), "# New\n")

    def test_file_not_found(self) -> None:
        self.use_index(page_documents(PATH, ["# Concurrency\n"]))
        self.assertEqual(expand_result("documentation/X/none.md"), "File not found: documentation/X/none.md")

    def test_a_path_written_as_apple_writes_it_finds_the_page(self) -> None:
        self.use_index([
            symbol_doc("documentation/SwiftUI/view/geometrygroup().md", "geometryGroup()", "SwiftUI"),
            symbol_doc("documentation/Speech/analyzerinputconverter/convert(_,at).md", "convert(_:at:)", "Speech")])
        for path in ("documentation/SwiftUI/View/geometryGroup()", "/documentation/swiftui/view/geometrygroup()/",
                     "https://developer.apple.com/documentation/swiftui/view/geometrygroup()?language=objc#Overview"):
            self.assertTrue(expand_result(path).startswith("# geometryGroup()\n"), path)
        for path in ("documentation/Speech/analyzerinputconverter/convert(_:at:).md",
                     "documentation/Speech/AnalyzerInputConverter/convert(_:at:)",
                     "documentation/speech/analyzerinputconverter/convert(_:at:)-1a4oh"):
            self.assertIn("# convert(_:at:)\n", expand_result(path), path)

    def test_a_path_with_the_wrong_punctuation_finds_the_page_and_any_other_names_the_one_above(self) -> None:
        self.use_index([symbol_doc("documentation/Foundation/nsstring.md", "NSString", "Foundation"), *(
            symbol_doc(f"documentation/Foundation/nsstring/{name}.md", name, "Foundation")
            for name in ("getlinestart(_,end,contentsend,for)", "getlinestart(_,end)"))])
        result = expand_result("documentation/Foundation/nsstring/getlinestart-endcontentsendfor.md")
        self.assertIn("# getlinestart(_,end,contentsend,for)\n", result)
        self.assertIn("is not in the docs: showing `documentation/Foundation/nsstring/getlinestart(_,end,contentsend,for).md`", result)
        missing = "documentation/Foundation/nsstring/getlinestart(_:).md"
        self.assertEqual(expand_result(missing), f"File not found: {missing}\nThe page above it is `documentation/Foundation/nsstring.md`")

    def test_path_length_is_counted_as_meilisearch_and_the_indexer_count_it(self) -> None:
        # Normalized (NFKD, lowercased): 'ﬁ' is 3 bytes but 'fi' (2) to Meilisearch, which
        # indexes such a path (the indexer's check passes it), and 'É' is 2 bytes but 'é'
        # decomposed (3), past the limit, so the indexer leaves that file out
        index = self.use_index([])
        ligatures = "documentation/X/" + "\ufb01" * 150 + ".md"
        self.assertGreater(len(ligatures.encode("utf-8")), apple_docs_mcp.MAX_FILTER_VALUE_BYTES)
        self.assertEqual(expand_result(ligatures), f"File not found: {ligatures}")
        self.assertEqual(len(index.fetches), 1)
        accents = "documentation/X/" + "\u00c9" * 150 + ".md"
        self.assertLessEqual(len(accents.encode("utf-8")), apple_docs_mcp.MAX_FILTER_VALUE_BYTES)
        with self.assertRaisesRegex(apple_docs_mcp.ToolError, r"file_path is too long \(469 bytes; max 468\)"):
            expand_result(accents)
        self.assertEqual(len(index.fetches), 1)

    def test_backend_failure_is_a_tool_error(self) -> None:
        class MeilisearchApiError(Exception):
            pass

        index = self.use_index([])
        failing = MagicMock(side_effect=MeilisearchApiError("index_not_found"))
        with patch.object(index, "get_documents", failing), self.assertRaises(apple_docs_mcp.ToolError):
            expand_result(PATH)
        self.assertEqual(failing.call_count, 1)  # an API error isn't retried


TOGGLE_BODY = "documentation/SwiftUI/togglestyle/makebody-configuration.md"


class TestInternalLinks(ToolTestCase):
    """A local link becomes the path of the page it leads to, for expand_result, when that
    page is in the docs; else a search for its file name."""

    @staticmethod
    def hints(content: str, page: str = TOGGLE_BODY) -> str:
        return apple_docs_mcp.transform_internal_links(content, page)

    def test_a_bare_link_is_relative_to_the_framework_directory_first(self) -> None:
        # How links have been written: SwiftUI/togglestyle/makebody-configuration.md's
        # Button is SwiftUI/button.md, though togglestyle/button.md exists too
        self.use_docs(["documentation/SwiftUI/button.md", "documentation/SwiftUI/togglestyle/button.md",
                       "documentation/SwiftUI/togglestyle/configuration.md",
                       "documentation/XCTest/handling-ui-interruptions.md"])
        self.assertEqual(self.hints("[`Button`](button.md)"),
                         "`Button` (-> expand_result: documentation/SwiftUI/button.md)")
        self.assertEqual(self.hints("[Handling UI interruptions](handling-ui-interruptions.md)",
                                    "documentation/XCTest/xctestcase/adduiinterruptionmonitor.md"),
                         "Handling UI interruptions (-> expand_result: documentation/XCTest/"
                         "handling-ui-interruptions.md)")
        # ...then to the page itself
        self.assertEqual(self.hints("[Configuration](configuration.md)"),
                         "Configuration (-> expand_result: documentation/SwiftUI/togglestyle/configuration.md)")

    def test_a_link_starting_with_dot_slash_is_relative_to_the_page_only(self) -> None:
        # A file-relative link whose page is gone never resolves to a page of the same name
        # at the framework's root
        self.use_docs(["documentation/SwiftUI/button.md", "documentation/SwiftUI/togglestyle/isOn.md"])
        self.assertEqual(self.hints("[isOn](./isOn.md) [Button](./button.md)"),
                         "isOn (-> expand_result: documentation/SwiftUI/togglestyle/isOn.md) "
                         "Button (-> search: button)")

    def test_a_link_starting_with_dot_dot_is_relative_to_the_page_first(self) -> None:
        self.use_docs(["documentation/Swift-Book/LanguageGuide/Functions.md", "documentation/Swift/task.md",
                       "documentation/SwiftUI/SwiftUI/view.md", "documentation/SwiftUI/view.md"])
        self.assertEqual(self.hints("[In-Out Parameters](../LanguageGuide/Functions.md)",
                                    "documentation/Swift-Book/ReferenceManual/Declarations.md"),
                         "In-Out Parameters (-> expand_result: documentation/Swift-Book/LanguageGuide/Functions.md)")
        # ...then to the framework directory
        self.assertEqual(self.hints("[Task](../Swift/task.md)", PATH),
                         "Task (-> expand_result: documentation/Swift/task.md)")
        # Both exist: the page's
        self.assertEqual(self.hints("[View](../SwiftUI/view.md)", "documentation/SwiftUI/text/init.md"),
                         "View (-> expand_result: documentation/SwiftUI/SwiftUI/view.md)")

    def test_another_frameworks_page_is_named_in_its_directorys_case(self) -> None:
        # Links lowercase another framework's directory, and the image's file system is
        # case-sensitive
        self.use_docs(["documentation/Swift/equatable.md", "documentation/SwiftUI/text.md"])
        self.assertEqual(self.hints("[Equatable](../swift/equatable.md)", "documentation/SwiftUI/text.md"),
                         "Equatable (-> expand_result: documentation/Swift/equatable.md)")
        self.assertEqual(self.hints("[Text](../swiftui/text.md)", "documentation/Swift/equatable.md"),
                         "Text (-> expand_result: documentation/SwiftUI/text.md)")

    def test_encoded_links_and_fragments(self) -> None:
        self.use_docs(["documentation/AuthenticationServices/session/complete(withcallbackurl).md",
                       "documentation/SwiftUI/button.md", "documentation/SwiftUI/text.md"])
        page = "documentation/AuthenticationServices/session.md"
        self.assertEqual(self.hints("[complete(withCallbackURL:)](./session/complete%28withcallbackurl%29.md)", page),
                         "complete(withCallbackURL:) (-> expand_result: documentation/AuthenticationServices/"
                         "session/complete(withcallbackurl).md)")
        # A page that isn't there is searched for by its decoded name
        self.assertEqual(self.hints("[cancel()](./session/cancel%28%29.md)", page),
                         "cancel() (-> search: session cancel())")
        # The hint is the page's path, without the fragment: expand_result takes a file path
        self.assertEqual(self.hints("See [Overview](button.md#overview) and [Gone](gone.md#x)."),
                         "See Overview (-> expand_result: documentation/SwiftUI/button.md) and "
                         "Gone (-> search: gone).")
        self.assertEqual(self.hints("[Text](../text.md#mentions)", "documentation/SwiftUI/button/init.md"),
                         "Text (-> expand_result: documentation/SwiftUI/text.md)")

    def test_link_text_with_brackets(self) -> None:
        # Topics links to symbols whose names hold brackets (ARKit/accessory.md)
        self.use_docs(["documentation/ARKit/accessory/locations.md", "documentation/ARKit/accessory/matrix.md"])
        content = ("- [var locations: [Accessory.LocationName]](accessory/locations.md)\n"
                   "- [func matrix() -> [[Float]]](accessory/matrix.md)\n"
                   "- [subscript(_:) -> [Int]](accessory/subscript.md)\n")
        self.assertEqual(self.hints(content, "documentation/ARKit/accessory.md"),
                         "- var locations: [Accessory.LocationName] (-> expand_result: documentation/ARKit/"
                         "accessory/locations.md)\n"
                         "- func matrix() -> [[Float]] (-> expand_result: documentation/ARKit/accessory/matrix.md)\n"
                         "- subscript(_:) -> [Int] (-> search: accessory subscript)\n")

    def test_links_that_stay(self) -> None:
        self.use_docs(["documentation/Foundation/httpcookie.md"])
        # A URL stays a link, and a page whose name starts with 'http' is a local page
        proposal = "[SE-0001](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0001-keywords.md)"
        self.assertEqual(self.hints(proposal), proposal)
        self.assertEqual(self.hints("[HTTPCookie](httpcookie.md)", "documentation/Foundation/urlrequest.md"),
                         "HTTPCookie (-> expand_result: documentation/Foundation/httpcookie.md)")
        # Links of other kinds stay as they are
        for content in ("[Apple](https://developer.apple.com/x)", "[Top](#overview)", "![Image](image.png)"):
            self.assertEqual(self.hints(content), content)
        # A path out of documentation/ is no page
        self.assertEqual(self.hints("[x](../../../../etc/passwd.md) [y](../../x.md)", "documentation/SwiftUI/a.md"),
                         "x (-> search: etc passwd) y (-> search: x)")
        # A path of only "." segments keeps its path as the search
        self.assertEqual(self.hints("[z](./.md)", "documentation/SwiftUI/a.md"), "z (-> search: ./)")

    def test_search_results_name_the_pages_of_their_links(self) -> None:
        self.use_docs(["documentation/SwiftUI/list.md"])
        self.use_index(page_documents("documentation/SwiftUI/button.md",
                                      ["# Button\n\nUse [List](list.md) or [Gone](gone.md).\n"],
                                      title="Button", framework="SwiftUI", kind="struct"))
        result = search_apple_docs("Button")
        self.assertIn("Use List (-> expand_result: documentation/SwiftUI/list.md) or Gone (-> search: gone).",
                      result)


class TestExtractSection(unittest.TestCase):
    """A section runs from its heading to the next heading of its level or a higher one."""

    # The DocC layout (render version 4): Apple's content headings at their own level
    # ('## Overview', its level-3 and level-4 headings under it)
    PAGE = ("# parameters\n\n**Kind**: property\n\nThe parameters.\n\n## Declaration\n\n```python\n"
            "# a comment\nparameters = {}\n```\n\n## Mentions\n\n- [Models](models.md)\n\n## Overview\n\n"
            "Text with ## inside.\n\n#### Configuration\n\nConfigure.\n\n### Building\n\nBuild.\n\n"
            "#### Debugging\n\nDebug.\n\n## Discussion\n\nDiscussed.\n\n"
            "## Topics\n\n### Group A\n\n- a\n\n### Group B\n\n- b\n\n## See Also\n\n- c\n")

    def section(self, name: str) -> str:
        return apple_docs_mcp.extract_section(self.PAGE, name)

    def test_a_level_2_section_ends_at_the_next_level_2_heading(self) -> None:
        # Level-1 lines are comments in code
        self.assertEqual(self.section("declaration"), "```python\n# a comment\nparameters = {}\n```")
        self.assertEqual(self.section("mentions"), "- [Models](models.md)")
        self.assertEqual(self.section("discussion"), "Discussed.")
        self.assertEqual(self.section("see_also"), "- c")

    def test_a_section_holds_its_deeper_headings(self) -> None:
        # Even a level-4 heading after text (an older rule cut '## Overview' at its first '####')
        self.assertEqual(self.section("overview"),
                         "Text with ## inside.\n\n#### Configuration\n\nConfigure.\n\n### Building\n\nBuild.\n\n"
                         "#### Debugging\n\nDebug.")
        self.assertEqual(self.section("topics"), "### Group A\n\n- a\n\n### Group B\n\n- b")
        self.assertEqual(self.section("building"), "Build.\n\n#### Debugging\n\nDebug.")
        self.assertEqual(self.section("group_b"), "- b")
        self.assertEqual(self.section("debugging"), "Debug.")

    def test_the_title_is_no_section(self) -> None:
        # A property named "parameters" would give its whole page
        self.assertEqual(self.section("parameters"), "")
        self.assertEqual(self.section("return_value"), "")
        self.assertEqual(apple_docs_mcp.extract_section("# T\n\n## Overview", "overview"), "")
        self.assertEqual(apple_docs_mcp.extract_section("## Overview  \nlast\n", "overview"), "last")

    def test_the_other_sources_pages_nest_by_level_too(self) -> None:
        # HIG: '## Platform considerations' / '### macOS' / '#### …'
        page = ("# Buttons\n\n## Platform considerations\n\n### macOS\n\n#### Push buttons\n\nPush.\n\n"
                "### visionOS\n\nIn space.\n\n## Resources\n\n#### Related\n\n- [Menus](menus.md)\n\n"
                "#### Videos\n\n- a talk\n")
        self.assertEqual(apple_docs_mcp.extract_section(page, "platform_considerations"),
                         "### macOS\n\n#### Push buttons\n\nPush.\n\n### visionOS\n\nIn space.")
        self.assertEqual(apple_docs_mcp.extract_section(page, "resources"),
                         "#### Related\n\n- [Menus](menus.md)\n\n#### Videos\n\n- a talk")
        self.assertEqual(apple_docs_mcp.extract_section(
            "# Privacy\n\n## Optional disclosure\n\nText.\n\n#### Programs\n\nMore.\n\n## Types\n\n- t\n",
            "optional_disclosure"), "Text.\n\n#### Programs\n\nMore.")


class TestToolDescriptions(unittest.TestCase):
    """What clients are told: a docstring's text before Args, and each parameter's Args
    entry (not its Returns section)."""

    @staticmethod
    def published() -> Dict[str, Any]:
        tools = asyncio.run(apple_docs_mcp.mcp.list_tools())
        return {tool.name: tool for tool in tools}

    def test_search_says_one_result_per_page_with_its_part(self) -> None:
        description = self.published()["search_apple_docs"].description
        self.assertIn("Returns one result per page", description)
        self.assertIn("'Part 3 of 6'", description)

    def test_expand_describes_parts(self) -> None:
        expand = self.published()["expand_result"]
        self.assertIn("comes in parts", expand.description)
        self.assertIn("'Parts 1-4 of 12 of `<path>`'", expand.description)
        part = expand.input_schema["properties"]["part"]
        self.assertEqual((part["type"], part["default"]), ("integer", 0))
        self.assertIn("Part of a long page to start from", part["description"])


MCP_HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
INITIALIZE = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
              "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                         "clientInfo": {"name": "test", "version": "1"}}}
# A 2026-07-28 request (no initialize): the envelope in params._meta, the method and tool in headers
META_2026 = {"io.modelcontextprotocol/protocolVersion": "2026-07-28",
             "io.modelcontextprotocol/clientCapabilities": {},
             "io.modelcontextprotocol/clientInfo": {"name": "test", "version": "1"}}


def request_2026(method: str, params: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, str]]:
    """A 2026-07-28 request's body and headers."""
    headers = dict(MCP_HEADERS, **{"MCP-Protocol-Version": "2026-07-28", "Mcp-Method": method})
    if "name" in params:
        headers["Mcp-Name"] = params["name"]
    return {"jsonrpc": "2.0", "id": 1, "method": method, "params": dict(params, _meta=META_2026)}, headers


def mcp_message(response: Any) -> Dict[str, Any]:
    """The JSON-RPC message of an /mcp reply, sent as JSON or as one SSE event."""
    if response.headers["content-type"].startswith("text/event-stream"):
        data = [line[5:].strip() for line in response.text.splitlines() if line.startswith("data:")]
        return dict(json.loads(data[-1]))
    return dict(response.json())


class TestHTTPApp(ToolTestCase):
    """The app main() serves (create_app), as clients reach it: which hosts and methods it
    answers, its rate limit, and an MCP exchange. Each test gets an app of its own."""

    def client(self, **settings: Any) -> Any:
        """A client of a new app, with these module settings; its requests carry
        Host: xdocs.dev unless they set another."""
        from starlette.testclient import TestClient
        for name, value in settings.items():
            patcher = patch.object(apple_docs_mcp, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        return self.enterContext(TestClient(apple_docs_mcp.create_app(), base_url="http://xdocs.dev"))

    def test_other_hosts_get_421(self) -> None:
        client = self.client()
        response = client.post("/mcp", json=INITIALIZE, headers=dict(MCP_HEADERS, Host="evil.example"))
        self.assertEqual(response.status_code, 421)
        self.assertEqual(client.get("/health", headers={"Host": "evil.example"}).status_code, 421)

    def test_allowed_hosts_with_and_without_port(self) -> None:
        client = self.client()
        for host in ["xdocs.dev", "www.xdocs.dev", "localhost", "127.0.0.1", "[::1]"]:
            for value in [host, host + ":8001"]:
                response = client.post("/mcp", json=INITIALIZE, headers=dict(MCP_HEADERS, Host=value))
                self.assertEqual(response.status_code, 200, value)

    def test_any_origin_with_cors(self) -> None:
        """MCP clients in a web page on another site can connect: any Origin is answered, with
        CORS headers on every reply, and a browser's preflight gets 204 without being counted."""
        client = self.client(RATE_LIMIT_REQUESTS=2)  # the two POSTs below
        for _ in range(3):
            preflight = client.options("/mcp", headers={
                "Origin": "https://evil.example", "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type, authorization, mcp-protocol-version"})
            self.assertEqual(preflight.status_code, 204)
        self.assertEqual({k: preflight.headers[k] for k in apple_docs_mcp.Cors.HEADERS}, apple_docs_mcp.Cors.HEADERS)
        response = client.post("/mcp", json=INITIALIZE, headers=dict(MCP_HEADERS, Origin="https://evil.example"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers.get_list("access-control-allow-origin"), ["*"])
        self.assertEqual(client.get("/health").headers.get_list("access-control-allow-origin"), ["*"])
        too_big = client.post("/mcp", content=b"x" * (5 * 1024 * 1024), headers=MCP_HEADERS)
        self.assertEqual((too_big.status_code, too_big.headers.get("access-control-allow-origin")), (413, "*"))

    def test_get_mcp_gets_405(self) -> None:
        response = self.client().get("/mcp", headers={"Accept": "text/event-stream"})
        self.assertEqual(response.status_code, 405)

    def test_initialize_then_a_tool_call(self) -> None:
        self.use_index(page_documents(PATH, ["# Concurrency\n\nasync let intro\n"]))
        client = self.client()
        reply = mcp_message(client.post("/mcp", json=INITIALIZE, headers=MCP_HEADERS))
        self.assertEqual(reply["result"]["serverInfo"]["version"], apple_docs_mcp.SERVER_VERSION)
        headers = dict(MCP_HEADERS, **{"MCP-Protocol-Version": "2025-06-18"})
        initialized = {"jsonrpc": "2.0", "method": "notifications/initialized"}
        self.assertEqual(client.post("/mcp", json=initialized, headers=headers).status_code, 202)
        call = {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                "params": {"name": "search_apple_docs", "arguments": {"query": "async let"}}}
        result = mcp_message(client.post("/mcp", json=call, headers=headers))["result"]
        self.assertFalse(result["isError"])
        self.assertIn(f"Path: `{PATH}`", result["content"][0]["text"])

    def test_2026_requests(self) -> None:
        """A 2026-07-28 client, which sends no initialize: server/discover, then a tool call."""
        self.use_index(page_documents(PATH, ["# Concurrency\n\nasync let intro\n"]))
        client = self.client()
        discover = mcp_message(client.post("/mcp", json=request_2026("server/discover", {})[0],
                                           headers=request_2026("server/discover", {})[1]))
        self.assertIn("2026-07-28", discover["result"]["supportedVersions"])
        body, headers = request_2026("tools/call", {"name": "search_apple_docs", "arguments": {"query": "async let"}})
        result = mcp_message(client.post("/mcp", json=body, headers=headers))["result"]
        self.assertFalse(result["isError"])
        self.assertIn(f"Path: `{PATH}`", result["content"][0]["text"])

    def test_deploy_sh_tool_call_is_answered(self) -> None:
        """Every production deploy fails unless the new container answers the tool call in
        mcp-server/deploy.sh with 'Search Results' (serves()): sent here as it is written there,
        a change to the tool, its arguments, the protocol or the reply's heading fails CI, not
        the deploy."""
        script = (Path(apple_docs_mcp.__file__).parent / "deploy.sh").read_text()
        call = script[script.index("CHECK=mcp-call"):script.index("*'Search Results'*")]
        headers = {name: value for name, value in re.findall(r'-H "([\w-]+): ([^"]*)"', call)
                   if name != "Authorization"}
        headers["Host"] = "xdocs.dev"  # ${ALLOWED_HOSTS%%,*} in the container
        body = re.search(r'-d "(.*)" \\\n', call)
        assert body is not None
        self.use_index(page_documents(PATH, ["# URLSession\n\nA URLSession coordinates tasks.\n"],
                                      title="URLSession", framework="Foundation", kind="class"))
        reply = self.client().post("/mcp", content=body.group(1).replace('\\"', '"'), headers=headers)
        self.assertEqual(reply.status_code, 200)
        self.assertIn("Search Results", reply.text)

    def test_no_subscription_streams(self) -> None:
        """The tool list never changes, so a 2026 client is told so and can't open a
        subscriptions/listen stream: each would hold a connection (uvicorn allows 100) and
        never carry an event."""
        client = self.client()
        discover = mcp_message(client.post("/mcp", json=request_2026("server/discover", {})[0],
                                           headers=request_2026("server/discover", {})[1]))
        capabilities = discover["result"]["capabilities"]
        self.assertFalse(capabilities["tools"]["listChanged"])
        self.assertFalse(capabilities["resources"]["subscribe"])
        body, headers = request_2026("subscriptions/listen", {"notifications": {"toolsListChanged": True}})
        self.assertEqual(mcp_message(client.post("/mcp", json=body, headers=headers))["error"]["code"], -32601)

    def test_tool_errors(self) -> None:
        """A tool's own error reaches the caller as an error result with its text; an unknown
        argument (a misspelt filter) is an error, not a search without it, and the log line
        names the argument without its value (the caller's data)."""
        self.use_index(page_documents(PATH, ["# Concurrency\n\nasync let intro\n"]))
        client = self.client()

        def call(arguments: Dict[str, Any]) -> Dict[str, Any]:
            body, headers = request_2026("tools/call", {"name": "search_apple_docs", "arguments": arguments})
            return dict(mcp_message(client.post("/mcp", json=body, headers=headers))["result"])

        empty = call({"query": ""})
        self.assertTrue(empty["isError"])
        self.assertTrue(empty["content"][0]["text"].endswith("Query cannot be empty"))
        with self.assertLogs("mcp.server.mcpserver.server", "INFO") as logs:
            misspelt = call({"query": "async let", "framwork": "SecretFramework"})
        self.assertTrue(misspelt["isError"])
        self.assertIn("Extra inputs are not permitted", misspelt["content"][0]["text"])
        self.assertIn("framwork", "\n".join(logs.output))
        self.assertNotIn("SecretFramework", "\n".join(logs.output))

    def test_tools_list_as_3_5_3_published_it(self) -> None:
        """Tools, argument schemas (names, types, defaults, limits) and annotations as 3.5.3
        (fastmcp) published them (tests/tools_list_3.5.3.json), but for what changed on purpose:
        fastmcp's _meta is gone, and since 3.8.0 the descriptions are rewritten (so none is
        compared) while the schemas carry no pydantic "title" keys, as fastmcp's didn't. Every
        tool and argument still has a description."""
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        headers = dict(MCP_HEADERS, **{"MCP-Protocol-Version": "2025-06-18"})
        tools = mcp_message(self.client().post("/mcp", json=request, headers=headers))["result"]["tools"]
        expected = json.loads(Path(__file__).with_name("tools_list_3.5.3.json").read_text())

        def without_descriptions(listed: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
            kept = []
            for item in listed:
                item = {key: value for key, value in item.items() if key not in ("_meta", "description")}
                schema = dict(item["inputSchema"])
                schema["properties"] = {
                    name: {key: value for key, value in argument.items() if key != "description"}
                    for name, argument in schema["properties"].items()}
                kept.append(dict(item, inputSchema=schema))
            return kept

        self.assertEqual(without_descriptions(tools), without_descriptions(expected))
        for published in tools:
            self.assertTrue(published["description"])
            for name, argument in published["inputSchema"]["properties"].items():
                self.assertTrue(argument["description"], f"{published['name']}.{name}")

    def test_no_description_breaks_a_line_inside_a_paragraph(self) -> None:
        """Clients show these texts as they are, so a docstring's wrapping would show."""
        client = self.client()
        initialized = mcp_message(client.post("/mcp", json=INITIALIZE, headers=MCP_HEADERS))["result"]
        request = {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
        headers = dict(MCP_HEADERS, **{"MCP-Protocol-Version": "2025-06-18"})
        tools = mcp_message(client.post("/mcp", json=request, headers=headers))["result"]["tools"]
        texts = [initialized["instructions"]]
        for published in tools:
            texts.append(published["description"])
            texts.extend(argument["description"] for argument in published["inputSchema"]["properties"].values())
        for text in texts:
            self.assertNotRegex(text, r"(?<!\n)\n(?!\n)")

    def test_rate_limit(self) -> None:
        """Past the limit a POST gets 429 and how long to wait; the API key bypasses the
        limit; a GET /mcp isn't counted or refused (it carries no MCP message)."""
        client = self.client(RATE_LIMIT_REQUESTS=2, MCP_API_KEY="key")
        for _ in range(2):
            self.assertEqual(client.post("/mcp", json=INITIALIZE, headers=MCP_HEADERS).status_code, 200)
        refused = client.post("/mcp", json=INITIALIZE, headers=dict(MCP_HEADERS, Origin="https://evil.example"))
        self.assertEqual(refused.status_code, 429)
        self.assertIn(int(refused.headers["retry-after"]), range(1, 61))
        self.assertEqual(refused.json()["retry_after"], int(refused.headers["retry-after"]))
        # A page on another site can read it
        self.assertEqual(refused.headers.get("access-control-allow-origin"), "*")
        self.assertIn("Retry-After", refused.headers["access-control-expose-headers"])
        keyed = client.post("/mcp", json=INITIALIZE, headers=dict(MCP_HEADERS, Authorization="Bearer key"))
        self.assertEqual(keyed.status_code, 200)
        self.assertEqual(client.get("/mcp", headers={"Accept": "text/event-stream"}).status_code, 405)


class TestRetries(ToolTestCase):
    """safe_get_documents retries like safe_search."""

    def test_get_documents_retries_a_transient_failure(self) -> None:
        class MeilisearchCommunicationError(Exception):
            pass

        index = self.use_index(page_documents(PATH, ["# Concurrency\n"]))
        fetch = index.get_documents
        calls: List[int] = []

        def flaky(params: Dict[str, Any]) -> SimpleNamespace:
            calls.append(1)
            if len(calls) == 1:
                raise MeilisearchCommunicationError("connection reset")
            return fetch(params)

        with patch.object(index, "get_documents", flaky), \
                patch.object(apple_docs_mcp, "init_meilisearch", lambda: True), \
                patch.object(apple_docs_mcp.time, "sleep"):
            chunks = get_file_chunks(PATH)
        self.assertEqual([c["content"] for c in chunks], ["# Concurrency\n"])
        self.assertEqual(len(calls), 2)


class TestSigils(ToolTestCase):
    """'@Name' and '#Name' name an attribute, property wrapper or macro: compared without the
    sigil, of the kinds so written, and a built-in attribute is searched in Swift's book."""

    def test_sigils_and_their_kinds(self) -> None:
        self.assertEqual(apple_docs_mcp.strip_sigils("@State var x # 1 #Preview a@b"), "State var x # 1 Preview a@b")
        self.assertEqual(apple_docs_mcp.sigil_kinds("@MainActor"), apple_docs_mcp.ATTRIBUTE_KINDS)
        self.assertEqual(apple_docs_mcp.sigil_kinds("#Preview"), ("macro",))
        self.assertEqual(apple_docs_mcp.sigil_kinds("State a@b # c"), ())
        self.assertNotIn("protocol", apple_docs_mcp.ATTRIBUTE_KINDS)
        boost = apple_docs_mcp.title_boost
        kinds = apple_docs_mcp.ATTRIBUTE_KINDS
        self.assertEqual(boost("State", "State", "struct", kinds), apple_docs_mcp.TITLE_EXACT_BOOST)
        # A macro titled with its arguments is the name; a property or protocol isn't one
        self.assertEqual(boost("Model()", "Model", "macro", kinds), apple_docs_mcp.TITLE_EXACT_BOOST)
        self.assertEqual(boost("model()", "Model", "macro", kinds), apple_docs_mcp.TITLE_NOCASE_BOOST)
        self.assertEqual(boost("state", "State", "property", kinds), 0.0)
        self.assertEqual(boost("Observable", "Observable", "protocol", kinds), 0.0)
        self.assertEqual(boost("State", "State", "article", kinds), apple_docs_mcp.TITLE_EXACT_BOOST)
        # Without a sigil, a macro's name(...) is a function of that name
        self.assertEqual(boost("Model()", "Model", "macro"), apple_docs_mcp.TITLE_FUNCTION_BOOST)

    def test_a_property_wrapper_past_the_top_matches(self) -> None:
        # (The fake index matches the query as typed; Meilisearch drops the '@')
        properties = [dict(symbol_doc(f"documentation/AppKit/class{i}/state.md", "state", "AppKit", kind="property"),
                           content="@State") for i in range(100)]
        state = dict(symbol_doc("documentation/SwiftUI/state.md", "State", "SwiftUI", kind="struct", rank=0.9),
                     content="@State")
        model = dict(symbol_doc("documentation/SwiftData/model().md", "Model()", "SwiftData", kind="macro",
                                api_name="Model", rank=0.9), content="@Model")
        index = self.use_index(properties + [state, model])
        result = search_apple_docs("@State", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "State")
        types = name_searches(index)[1]
        self.assertEqual((types["q"], types["filter"]),
                         ("State", 'api_name = "State" AND kind IN ["class", "struct", "enum", "actor", '
                                   '"typealias", "macro"]'))
        self.assertIn("and the symbols named 'State')", result)
        # A macro is named by '@Name' too, and the 'state' properties aren't
        self.assertEqual(result_titles(search_apple_docs("@Model", summary_mode=True))[0], "Model()")
        self.assertEqual(apple_docs_mcp.calculate_relevance_score(dict(properties[0], _rankingScore=1.0), "@State"),
                         0.8)

    def test_a_symbol_named_with_a_sigil_or_punctuation_is_named(self) -> None:
        # '#Preview macro' is no sentence starting with a capital, and '~Copyable' names Copyable
        # (The fake index matches the query as typed; Meilisearch drops the sigil)
        other = dict(symbol_doc("documentation/Xcode/debugging.md", "Debugging in Xcode", "Xcode", kind="article",
                                rank=0.9), content="#Preview macro noncopyable types ~Copyable")
        preview = dict(symbol_doc("documentation/SwiftUI/preview(_:body).md", "Preview(_:body:)", "SwiftUI",
                                  kind="macro", api_name="Preview", rank=0.8), content="#Preview macro")
        copyable = dict(symbol_doc("documentation/Swift/copyable.md", "Copyable", "Swift", kind="protocol",
                                   rank=0.8), content="noncopyable types ~Copyable")
        self.use_index([other, preview])
        self.assertEqual(result_titles(search_apple_docs("#Preview macro", summary_mode=True))[0], "Preview(_:body:)")
        self.use_index([other, copyable])
        self.assertEqual(result_titles(search_apple_docs("noncopyable types ~Copyable", summary_mode=True))[0],
                         "Copyable")
        # A sentence's first word is still no name, and one word alone isn't named among others
        boost = apple_docs_mcp.named_symbol_boost
        hit = {"api_name": "Preview", "kind": "macro"}
        self.assertEqual(boost(hit, ["Preview", "macro"], "Preview macro"), 0.0)
        self.assertEqual(boost(hit, ["(Preview)"], "(Preview)"), 0.0)
        # ...and a comparison's "vs" doesn't make it a sentence
        self.assertEqual(boost(dict(hit, api_name="Text"), ["Text", "vs", "Label"], "Text vs Label"),
                         apple_docs_mcp.NAMED_SYMBOL_BOOST)

    def test_a_builtin_attribute_is_searched_in_the_swift_book(self) -> None:
        attributes = dict(symbol_doc("documentation/Swift-Book/ReferenceManual/Attributes.md", "Attributes",
                                     "Swift-Book", kind="article"), content="escaping attribute objc attribute")
        other = dict(symbol_doc("documentation/Swift/withoutactuallyescaping.md", "withoutActuallyEscaping(_:do:)",
                                "Swift", kind="function", rank=0.9), content="escaping closures")
        index = self.use_index([other, attributes])
        result = search_apple_docs("@escaping", summary_mode=True)
        self.assertEqual(result_titles(result), ["Attributes"])
        self.assertIn("No type or macro is named 'escaping': results for 'escaping attribute'", result)
        self.assertIn("escaping attribute", [s["q"] for s in index.searches])
        # A type or macro of that name is the answer instead
        # (The fake index matches the query as typed; Meilisearch drops the '@')
        wrapper = dict(symbol_doc("documentation/X/escaping.md", "escaping", "X", kind="struct"),
                       content="@escaping")
        self.use_index([other, attributes, wrapper])
        result = search_apple_docs("@escaping", summary_mode=True)
        self.assertNotIn("No type or macro", result)
        self.assertEqual(result_titles(result)[0], "escaping")

    def test_expand_result_reads_a_sigil_name(self) -> None:
        state = symbol_doc("documentation/SwiftUI/state.md", "State", "SwiftUI", kind="struct")
        member = symbol_doc("documentation/AppKit/nsview/state.md", "State", "AppKit", kind="property")
        model = symbol_doc("documentation/SwiftData/model().md", "Model()", "SwiftData", kind="macro",
                           api_name="Model")
        protocol = symbol_doc("documentation/X/model.md", "Model", "X", kind="protocol")
        index = self.use_index([member, state, model, protocol])
        result = expand_result("@State")
        self.assertTrue(result.startswith("# State\n"))
        self.assertEqual(index.fetches[-1]["filter"], 'file_path = "documentation/SwiftUI/state.md"')
        # AppKit's property named so can't be written '@State'
        self.assertNotIn("also matches", result)
        self.assertIn("also matches pages in AppKit", expand_result("State"))
        # '@Model': the macro, not a protocol (which can't be an attribute)
        self.assertTrue(expand_result("@Model").startswith("# Model()\n"))
        self.assertEqual(expand_result("@Nothing").splitlines()[0], "Symbol '@Nothing' not found")


class TestNamedFrameworks(ToolTestCase):
    """A framework the query names restricts the name lookups to it, for the rest of the query."""

    FRAMEWORKS = ["CareKit/CareKitStore", "CareKit/CareKitUI", "AppIntents", "WidgetKit", "Photos", "PhotosUI",
                  "swift-log/Logging", "SwiftUI"]

    def use_frameworks(self, documents: List[Dict[str, Any]]) -> FakeIndex:
        stubs = [symbol_doc(f"documentation/{name}/{name.lower()}.md", name.split("/")[-1], name, kind="module")
                 for name in self.FRAMEWORKS]
        return self.use_index(documents + stubs)

    def test_named_frameworks(self) -> None:
        self.use_frameworks([])
        named = apple_docs_mcp.named_frameworks
        self.assertEqual(named("CareKit OCKTask"), ("OCKTask", ["CareKit/CareKitStore", "CareKit/CareKitUI"]))
        self.assertEqual(named("CareKitStore OCKTask"), ("OCKTask", ["CareKit/CareKitStore"]))
        self.assertEqual(named("App Intents AppIntent"), ("AppIntent", ["AppIntents"]))
        self.assertEqual(named("WidgetKit timeline provider"), ("timeline provider", ["WidgetKit"]))
        self.assertEqual(named("swift-log logger"), ("logger", ["swift-log/Logging"]))
        # The longest run of words from each word ('Photos UI' is PhotosUI, not Photos)
        self.assertEqual(named("Photos UI picker"), ("picker", ["PhotosUI"]))
        # One word, nothing named, or nothing else left
        for query in ("CareKit", "OCKTask", "timeline provider", "CareKit SwiftUI"):
            self.assertEqual(named(query), (query, []), query)
        rest = apple_docs_mcp.without_framework_words
        self.assertEqual(rest("CareKit OCKTask", "CareKit/CareKitStore"), "OCKTask")
        self.assertEqual(rest("swift log Logger", "swift-log/Logging"), "Logger")

    def test_the_rest_is_looked_up_within_the_named_framework(self) -> None:
        events = [dict(symbol_doc(f"documentation/SPI/CareKit/CareKitStore/ocktaskevents{i}.md", f"OCKTaskEvents{i}",
                                  "CareKit/CareKitStore", kind="struct", rank=0.99), content="CareKit OCKTask")
                  for i in range(3)]
        # Not in the top matches (Meilisearch ranked it 105th), found by its name
        task = dict(symbol_doc("documentation/SPI/CareKit/CareKitStore/ocktask.md", "OCKTask", "CareKit/CareKitStore",
                               kind="struct", rank=0.9), content="OCKTask")
        index = self.use_frameworks(events + [task])
        result = search_apple_docs("CareKit OCKTask", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "OCKTask")
        types = [s for s in name_searches(index) if "api_name =" in s.get("filter", "")][0]
        self.assertEqual((types["q"], types["filter"]),
                         ("OCKTask", 'framework IN ["CareKit/CareKitStore", "CareKit/CareKitUI"] AND '
                                     f'api_name = "OCKTask" AND {apple_docs_mcp.TYPE_KINDS_FILTER}'))

    def test_the_whole_query_still_spells_a_name(self) -> None:
        # 'photos picker' names Photos, but spells PhotosUI's PhotosPicker
        picker = symbol_doc("documentation/PhotosUI/photospicker.md", "PhotosPicker", "PhotosUI", kind="struct")
        article = dict(symbol_doc("documentation/Photos/picking.md", "Picking photos", "Photos", kind="article",
                                  rank=0.99), content="photos picker")
        index = self.use_frameworks([article, picker])
        result = search_apple_docs("photos picker", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "PhotosPicker")
        self.assertIn(("photospicker", 'api_name = "photospicker"'),
                      [(s["q"], s.get("filter")) for s in index.searches])


class TestFrameworkNames(ToolTestCase):
    """The framework a tool is given names its value by its letters and digits, a group of
    nested modules, or one of their parts; an exact value wins (unlike a query's names)."""

    FRAMEWORKS = ["CareKit/CareKitStore", "CareKit/CareKitUI", "CoreData", "SwiftUI", "Swift-Org/Migration",
                  "Vision", "Accessibility", "AppIntents"]

    def use_frameworks(self, documents: List[Dict[str, Any]]) -> FakeIndex:
        stubs = [symbol_doc(f"documentation/{name}/{name.split('/')[-1].lower()}.md", name.split("/")[-1], name,
                            kind="module") for name in self.FRAMEWORKS]
        return self.use_index(documents + stubs)

    def test_search_resolves_the_framework(self) -> None:
        task = symbol_doc("documentation/CareKit/CareKitStore/ocktask.md", "OCKTask", "CareKit/CareKitStore",
                          kind="struct")
        ui = symbol_doc("documentation/CareKit/CareKitUI/ocktaskview.md", "OCKTaskView", "CareKit/CareKitUI",
                        kind="class")
        migration = symbol_doc("documentation/Swift-Org/Migration/task.md", "Task migration", "Swift-Org/Migration",
                               kind="article")
        data = symbol_doc("documentation/CoreData/task.md", "Task entity", "CoreData", kind="class")
        self.use_frameworks([task, ui, migration, data])
        # A group is all of its values (a part is only itself), a name with spaces or case is the value
        for framework, titles in (("CareKit", ["OCKTask", "OCKTaskView"]), ("carekitui", ["OCKTaskView"]),
                                  ("Swift Org", ["Task migration"]), ("Core Data", ["Task entity"])):
            result = search_apple_docs("task", framework=framework, summary_mode=True)
            self.assertEqual(sorted(t for t in result_titles(result) if t not in self.FRAMEWORKS), sorted(titles),
                             framework)
        # The header names the values a name resolved to, and a name no value has is still an unknown framework
        header = search_apple_docs("OCKTask", framework="CareKit", summary_mode=True)
        self.assertIn("Framework: CareKit (CareKit/CareKitStore, CareKit/CareKitUI)\n", header)
        self.assertIn("Framework: swiftui\n", search_apple_docs("Task", framework="swiftui", summary_mode=True))
        missing = search_apple_docs("Qqq", framework="CareKit", summary_mode=True)
        self.assertNotIn("is not a framework", missing)
        self.assertIn("'Carekat' is not a framework", search_apple_docs("Qqq", framework="Carekat", summary_mode=True))

    def test_list_frameworks_counts_pages_not_chunks(self) -> None:
        self.use_index(page_documents(PATH, ["# One\n", "## Two\n", "## Three\n"])
                       + [symbol_doc("documentation/Swift/task.md", "Task", "Swift", kind="struct")])
        listed = list_frameworks()
        self.assertIn("Swift-Book", listed)
        self.assertRegex(listed, r"Swift-Book\s+\(1 page\)")

    def test_an_index_built_before_chunk_index_is_filterable_counts_without_the_filter(self) -> None:
        index = self.use_index(page_documents(PATH, ["# One\n", "## Two\n"]))
        without = [name for name in FILTERABLE if name != "chunk_index"]
        with patch.object(apple_docs_mcp, "filterable_attributes", lambda: without):
            listed = list_frameworks()
        # A filter on it would fail the search: the counts are its documents'
        self.assertNotIn("filter", index.searches[0])
        self.assertRegex(listed, r"Swift-Book\s+\(2 pages\)")

    def test_expand_result_and_list_frameworks_resolve_it_too(self) -> None:
        self.use_frameworks([symbol_doc("documentation/CareKit/CareKitStore/ocktask.md", "OCKTask",
                                        "CareKit/CareKitStore", kind="struct")])
        self.assertTrue(expand_result("OCKTask", framework="CareKit").startswith("# OCKTask\n"))
        self.assertTrue(expand_result("OCKTask", framework="Care Kit Store").startswith("# OCKTask\n"))
        listed = list_frameworks(query="swift org")
        self.assertIn("Frameworks matching 'swift org' (1 of 8):", listed)
        self.assertIn("Swift-Org/Migration", listed)


class TestModulePages(ToolTestCase):
    """A query that is a framework's name, alone or with 'framework', 'docs'…, joins its module page."""

    FRAMEWORKS = ["Vision", "Accessibility", "AppIntents", "CareKit/CareKitStore", "CareKit/CareKitUI"]

    def use_frameworks(self, documents: List[Dict[str, Any]]) -> FakeIndex:
        # The module pages are titled as the framework (no spaces): Meilisearch ranks them by the words
        stubs = [dict(symbol_doc(f"documentation/{name}/{name.split('/')[-1].lower()}.md", name.split("/")[-1],
                                 name, kind="module", rank=0.5), content="") for name in self.FRAMEWORKS]
        return self.use_index(documents + stubs)

    def test_a_framework_name_with_a_descriptor_word_gets_its_module_page(self) -> None:
        # The top matches are pages about the name; the module page, ranked 0.5 by Meilisearch, joins them
        pages = [dict(symbol_doc(f"documentation/Vision/article{i}.md", f"Vision article {i}", "Vision",
                                 kind="article", rank=0.9), content="vision framework") for i in range(3)]
        self.use_frameworks(pages)
        for query in ("Vision framework", "vision docs", "Vision", "vision API overview"):
            self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True))[0], "Vision", query)
        # One word the framework is written as ('AppIntents' for 'App Intents'), and the nested ones' group
        self.assertEqual(result_titles(search_apple_docs("App Intents framework", summary_mode=True)), ["AppIntents"])
        self.assertEqual(sorted(result_titles(search_apple_docs("CareKit", summary_mode=True))),
                         ["CareKitStore", "CareKitUI"])
        # Words that name no framework change nothing
        self.assertNotIn("Vision", result_titles(search_apple_docs("framework article", summary_mode=True)))

    def test_a_page_titled_as_typed_stays_first(self) -> None:
        article = dict(symbol_doc("documentation/Accessibility/accessibility-api.md", "Accessibility API",
                                  "Accessibility", kind="article"), content="accessibility api")
        self.use_frameworks([article])
        self.assertEqual(result_titles(search_apple_docs("Accessibility API", summary_mode=True))[:2],
                         ["Accessibility API", "Accessibility"])

    def test_a_group_name_keeps_the_page_titled_with_it_first(self) -> None:
        # CareKit names no framework value itself, only the group of CareKitStore and CareKitUI
        title = symbol_doc("documentation/HIG/carekit.md", "CareKit", "HIG", kind="article")
        self.use_frameworks([dict(title, content="carekit")])
        titles = result_titles(search_apple_docs("CareKit", summary_mode=True))
        self.assertEqual((titles[0], sorted(titles[1:])), ("CareKit", ["CareKitStore", "CareKitUI"]))

    def test_the_explicit_framework_and_a_sigil_are_respected(self) -> None:
        pages = [dict(symbol_doc("documentation/AppIntents/intent.md", "Intent", "AppIntents", kind="struct"),
                      content="vision framework")]
        self.use_frameworks(pages)
        self.assertNotIn("Vision", result_titles(search_apple_docs("Vision framework", framework="AppIntents",
                                                                    summary_mode=True)))
        self.assertNotIn("Vision", result_titles(search_apple_docs("@Vision", summary_mode=True)))


class TestCallSyntax(ToolTestCase):
    """A call written as in Swift finds the initializer or member it calls."""

    @staticmethod
    def docs() -> List[Dict[str, Any]]:
        def init(path: str, title: str, content: str = "") -> Dict[str, Any]:
            return dict(symbol_doc(path, title, "Foundation", kind="init", api_name="init"), content=content)

        return [
            symbol_doc("documentation/UIKit/uiimage.md", "UIImage", "UIKit", kind="class", rank=0.5),
            init("documentation/UIKit/uiimage/init(systemname).md", "init(systemName:)", "UIImage systemName"),
            init("documentation/UIKit/uiimage/init(systemname,withconfiguration).md",
                 "init(systemName:withConfiguration:)", "UIImage systemName"),
            init("documentation/UIKit/uiimage/init(named).md", "init(named:)", "UIImage"),
            symbol_doc("documentation/UIKit/uiimageview/image.md", "image", kind="property", rank=0.99),
            symbol_doc("documentation/Swift/int.md", "Int", "Swift", kind="struct", rank=0.5),
            init("documentation/Swift/int/init(_).md", "init(_:)"),
            init("documentation/Swift/int/init(_,radix).md", "init(_:radix:)"),
            init("documentation/Swift/double/init(_).md", "init(_:)"),
            symbol_doc("documentation/Foundation/url.md", "URL", "Foundation", kind="struct", rank=0.5),
            init("documentation/Foundation/url/init(string).md", "init?(string:)", "URL init string"),
            init("documentation/Foundation/url/init(string,encodinginvalidcharacters).md",
                 "init?(string:encodingInvalidCharacters:)", "URL init string"),
            init("documentation/Foundation/nsurl/init(string).md", "init(string:)", "URL init string"),
            # A type whose directory has a hash suffix; a generic's arguments hold parentheses
            symbol_doc("documentation/Swift/array-4hs2q.md", "Array", "Swift", kind="struct", rank=0.5),
            init("documentation/Swift/array-4hs2q/init(repeating).md", "init(repeating:)", "Array"),
            symbol_doc("documentation/SwiftUI/button.md", "Button", "SwiftUI", kind="struct", rank=0.5),
            init("documentation/SwiftUI/button/init(_).md", "init(_:)", "Button SwiftUI"),
            # Types of one name, the framework's own after more nested ones than are looked up
            *[symbol_doc(f"documentation/Kit/type{i}/label.md", "Label", "Kit", kind="struct") for i in range(9)],
            symbol_doc("documentation/SwiftUI/label.md", "Label", "SwiftUI", kind="struct", rank=0.5),
            init("documentation/SwiftUI/label/init(_,systemimage).md", "init(_:systemImage:)", "Label systemImage"),
        ]

    def test_a_call_finds_the_initializers_of_its_type(self) -> None:
        index = self.use_index(self.docs())
        # The labels are those of the call: 'systemName:' is a full match, an initializer
        # that has more labels follows, and one that has none of them is left out
        result = search_apple_docs('UIImage(systemName: "star")', summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["init(systemName:)", "init(systemName:withConfiguration:)"])
        self.assertIn("## 1. init(systemName:) (100%)", result)
        self.assertNotIn("init(named:)", result_titles(result)[:3])
        # The main search isn't rewritten: its query is the one typed
        self.assertEqual(index.searches[0]["q"], 'UIImage(systemName: "star")')
        # An argument without a label is '_': Int's initializer, not Double's of the same title
        result = search_apple_docs("Int(_:)", summary_mode=True)
        self.assertEqual(re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)[0], "documentation/Swift/int/init(_).md")
        # A failable initializer's '?' is no wildcard; the type's own pages, not those of the
        # same title under another type (NSURL's)
        result = search_apple_docs("URL.init?(string:)", summary_mode=True)
        self.assertEqual(re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)[:2],
                         ["documentation/Foundation/url/init(string).md",
                          "documentation/Foundation/url/init(string,encodinginvalidcharacters).md"])
        # A type whose directory ends in a hash, a generic with parentheses, the labels of the call
        # (an argument's '->' or '>' closes nothing)
        result = search_apple_docs("Array<(Int, String)>(repeating: (0, \"a\"))", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "init(repeating:)")
        self.assertIn("## 1. init(repeating:) (100%)", result)
        result = search_apple_docs("Label(_:systemImage:)", summary_mode=True)
        self.assertIn("## 1. init(_:systemImage:) (100%)", result)
        # A parenthetical after a name is no call: the type stays first
        self.assertEqual(result_titles(search_apple_docs("Button (SwiftUI)", summary_mode=True))[0], "Button")
        # A name that is no type looks nothing up
        index.searches.clear()
        search_apple_docs("print(_:)", summary_mode=True)
        self.assertEqual([s["filter"] for s in index.searches if "STARTS WITH" in s.get("filter", "")], [])


class TestPluralNames(ToolTestCase):
    """A plural name also finds the type named by its singular."""

    def test_a_type_by_the_singular_of_a_name(self) -> None:
        optional = dict(symbol_doc("documentation/Swift/optional.md", "Optional", "Swift", kind="enum", rank=0.5),
                        content="A type that represents either a wrapped value or the absence of a value")
        properties = [dict(symbol_doc(f"documentation/Swift/type{i}/optionalstring.md", "optionalString", "Swift",
                                      kind="property", rank=0.9), content="optionals") for i in range(3)]
        tips = dict(symbol_doc("documentation/TipKit/tips.md", "Tips", "TipKit", kind="enum"),
                    content="TipKit tips")
        tip = symbol_doc("documentation/TipKit/tip.md", "Tip", "TipKit", kind="protocol")
        # (the types named so, within the frameworks the query names)
        other = symbol_doc("documentation/Other/optional.md", "Optional", "Other", kind="enum", rank=0.5)
        stubs = [symbol_doc(f"documentation/{name}/{name.lower()}.md", name, name, kind="module")
                 for name in ("Swift", "TipKit", "Other")]
        index = self.use_index([optional, other, tips, tip] + properties + stubs)
        result = search_apple_docs("Swift optionals", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "Optional")
        self.assertEqual(re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)[0], "documentation/Swift/optional.md")
        # Below the page titled with the plural itself, as the singular scores
        result = search_apple_docs("TipKit tips", summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["Tips", "Tip"])
        self.assertIn("## 2. Tip (97%)", result)
        # A word that isn't a plural (ending in 'us') adds no request
        index.searches.clear()
        search_apple_docs("Swift status", summary_mode=True)
        self.assertFalse([s for s in index.searches if s.get("q") == "statu"])


class TestDottedNames(ToolTestCase):
    """'Type.member' finds the member's page under its type."""

    def test_parent_name(self) -> None:
        parent = apple_docs_mcp.parent_name
        self.assertEqual(parent("documentation/StoreKit/product/purchase(options).md"), "product")
        self.assertEqual(parent("documentation/SwiftUI/text-swift.struct/font(_).md"), "text")
        self.assertEqual(parent("documentation/UIKit/uicontentunavailableconfiguration-c.class/button.md"),
                         "uicontentunavailableconfiguration")
        # A page at its framework's root is under its framework ('SwiftUI.Text')
        self.assertEqual(parent("documentation/SwiftUI/text.md"), "swiftui")
        self.assertEqual(parent("x.md"), "")

    def test_a_member_under_its_type(self) -> None:
        error = dict(symbol_doc("documentation/StoreKit/product/purchaseerror.md", "Product.PurchaseError",
                                "StoreKit", kind="enum", api_name="PurchaseError", rank=0.99),
                     content="Product purchase")
        other = dict(symbol_doc("documentation/StoreKit/transaction/purchase.md", "purchase", "StoreKit",
                                kind="method", rank=0.95), content="Product purchase")
        member = dict(symbol_doc("documentation/StoreKit/product/purchase(options).md", "purchase(options:)",
                                 "StoreKit", kind="method", api_name="purchase", rank=0.9),
                      content="Product purchase")
        async_ = dict(symbol_doc("documentation/Dispatch/dispatchqueue/async(execute).md", "async(execute:)",
                                 "Dispatch", kind="method", api_name="async", rank=0.5),
                      content="DispatchQueue main async")
        index = self.use_index([error, other, member, async_])
        result = search_apple_docs("Product.purchase", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "purchase(options:)")
        self.assertEqual(member["file_path"], re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)[0])
        self.assertIn(("Product purchase", 'api_name = "purchase"'), [(s["q"], s.get("filter"))
                                                                       for s in index.searches])
        # A chain names the last component under any earlier one
        self.assertEqual(result_titles(search_apple_docs("DispatchQueue.main.async", summary_mode=True))[0],
                         "async(execute:)")
        # Within a longer query, as a named symbol
        score = apple_docs_mcp.calculate_relevance_score
        self.assertEqual(score(dict(member, _rankingScore=1.0, _dotted="whole"), "Product.purchase"), 0.95)
        self.assertEqual(score(dict(member, _rankingScore=1.0, _dotted="part"), "StoreKit Product.purchase"), 0.9)

    def test_a_failable_init_is_no_wildcard(self) -> None:
        init = dict(symbol_doc("documentation/Foundation/url/init(string).md", "init(string:)", "Foundation",
                               kind="init", api_name="init"), content="URL.init(string:)")
        index = self.use_index([init])
        result = search_apple_docs("URL.init?(string:)", summary_mode=True)
        self.assertEqual(result_titles(result), ["init(string:)"])
        self.assertEqual(index.searches[0]["q"], "URL.init(string:)")
        self.assertIn("Search Results: URL.init?(string:)", result)

    def test_a_query_of_many_dotted_names_is_capped(self) -> None:
        member = dict(symbol_doc("documentation/StoreKit/product/purchase(options).md", "purchase(options:)",
                                 "StoreKit", kind="method", api_name="purchase"), content="a b c Product purchase")
        index = self.use_index([member])
        search_apple_docs(" ".join(f"a.x{i}" for i in range(40)), summary_mode=True)
        candidates = [s for s in index.searches if "api_name =" in s.get("filter", "")]
        self.assertEqual(len(candidates), apple_docs_mcp.DOTTED_NAMES_MAX)
        # The candidates' paths only: their pages are fetched by the second search
        self.assertEqual({tuple(s["attributesToRetrieve"]) for s in candidates}, {("file_path",)})

    def test_expand_result_reads_a_dotted_name(self) -> None:
        member = symbol_doc("documentation/StoreKit/product/purchase(options).md", "purchase(options:)", "StoreKit",
                            kind="method", api_name="purchase")
        overload = symbol_doc("documentation/StoreKit/product/purchase(confirmin,options).md",
                              "purchase(confirmIn:options:)", "StoreKit", kind="method", api_name="purchase")
        nested = symbol_doc("documentation/Combine/publishers/map.md", "Publishers.Map", "Combine", kind="struct",
                            api_name="Map")
        self.use_index([dict(doc, content=f"# {doc['title']}\nProduct purchase") for doc in (overload, member)]
                       + [nested])
        # The simplest overload
        self.assertTrue(expand_result("Product.purchase").startswith("# purchase(options:)\n"))
        # A dotted title is still its page
        self.assertTrue(expand_result("Publishers.Map").startswith("# Publishers.Map\n"))
        self.assertEqual(expand_result("Product.refund").splitlines()[0], "Symbol 'Product.refund' not found")


class TestTieBreaks(ToolTestCase):
    """Equally relevant results: a deprecated page after the others."""

    def test_a_deprecated_page_after_its_equals(self) -> None:
        deprecated = dict(symbol_doc("documentation/RealityKit/a/accessibilitylabel.md", "accessibilityLabel",
                                     "RealityKit", kind="property"), deprecated=True)
        current = symbol_doc("documentation/SpriteKit/sknode/accessibilitylabel.md", "accessibilityLabel",
                             "SpriteKit", kind="property")
        self.use_index([deprecated, current])
        paths = re.findall(r"^Path: `([^`]+)`$", search_apple_docs("accessibilityLabel", summary_mode=True),
                           re.MULTILINE)
        self.assertEqual(paths, [current["file_path"], deprecated["file_path"]])

    def test_pages_of_one_title_go_the_most_linked_first(self) -> None:
        # 'init(from:)' titles 388 pages: they tie, the shallower path wins, unless a page
        # more pages link to (its imp) is of the same title
        shallow = symbol_doc("documentation/Foundation/init(from:).md", "init(from:)", "Foundation", kind="init")
        linked = dict(symbol_doc("documentation/Swift/decodable/init(from:).md", "init(from:)", "Swift", kind="init"),
                      imp=7005)
        deeper = symbol_doc("documentation/Foundation/a/b/init(from:).md", "init(from:)", "Foundation", kind="init")
        self.use_index([shallow, deeper, linked])
        paths = lambda: re.findall(r"^Path: `([^`]+)`$", search_apple_docs("init(from:)", summary_mode=True),
                                   re.MULTILINE)
        self.assertEqual(paths(), [linked["file_path"], shallow["file_path"], deeper["file_path"]])
        # Only the pages of one title: a page of another title that scores alike stays behind
        # the more general ones, however much is linked to it
        first = symbol_doc("documentation/UIKit/a/sheet(a).md", "sheet(a)", "UIKit", kind="method")
        second = dict(symbol_doc("documentation/UIKit/a/b/c/sheet(b).md", "sheet(b)", "UIKit", kind="method"), imp=9005)
        self.use_index([second, first])
        self.assertEqual(result_titles(search_apple_docs("sheet", summary_mode=True)), ["sheet(a)", "sheet(b)"])

    def test_the_overloads_of_one_symbol_stay_together_with_the_preferred_one_first(self) -> None:
        # A suffixed overload more pages link to must not outrank DocC's preferred (unsuffixed) page,
        # and the family goes by its most linked page, ahead of another symbol's page of that title
        preferred = dict(symbol_doc("documentation/SwiftUI/view/onchange(of,initial,_).md", "onChange(of:initial:_:)",
                                    "SwiftUI", kind="method"), imp=1001)
        overload = dict(symbol_doc("documentation/SwiftUI/view/onchange(of,initial,_)-4psgg.md",
                                   "onChange(of:initial:_:)", "SwiftUI", kind="method"), imp=9005)
        other = dict(symbol_doc("documentation/SwiftUI/scene/onchange(of,initial,_).md", "onChange(of:initial:_:)",
                                "SwiftUI", kind="method"), imp=5005)
        self.use_index([overload, other, preferred])
        paths = re.findall(r"^Path: `([^`]+)`$", search_apple_docs("onChange(of:initial:_:)", summary_mode=True),
                           re.MULTILINE)
        self.assertEqual(paths, [preferred["file_path"], overload["file_path"], other["file_path"]])
        self.assertIs(apple_docs_mcp.pick_symbol([overload, other, preferred], "onChange"), preferred)

    def test_types_of_one_name_go_the_most_linked_first(self) -> None:
        # 'view controller' spells UIViewController, AppKit's and AuthenticationServices' types
        def view_controller(framework: str, prefix: str, imp: int, platforms: List[str]) -> Dict[str, Any]:
            return dict(symbol_doc(f"documentation/{framework}/{prefix.lower()}viewcontroller.md",
                                   f"{prefix}ViewController", framework, kind="class", rank=0.5,
                                   platforms=platforms), api_name_unprefixed="ViewController", imp=imp)
        self.use_index([view_controller("AuthenticationServices", "AS", 12, ALL_PLATFORMS),
                        view_controller("UIKit", "UI", 36012, ["iOS"]),
                        view_controller("AppKit", "NS", 21004, ["macOS"])])
        self.assertEqual(result_titles(search_apple_docs("view controller", summary_mode=True)),
                         ["UIViewController", "NSViewController", "ASViewController"])

    def test_a_package_copy_of_an_inherited_symbol_is_left_out_unless_searched_within_its_package(self) -> None:
        original = symbol_doc("documentation/SwiftUI/view/sheet.md", "sheet(isPresented:content:)", "SwiftUI",
                              kind="method")
        copies = [dict(symbol_doc(f"documentation/SPI/CareKit/CareKitUI/{name}/sheet.md", "sheet(isPresented:content:)",
                                  "CareKit/CareKitUI", kind="method"), inherited=True)
                  for name in ("linkview", "headerview")]
        # A copy of a symbol no page of the results has stays: it is the only one
        lone = dict(symbol_doc("documentation/SPI/CareKit/CareKitUI/linkview/tint.md", "tint(_:)",
                               "CareKit/CareKitUI", kind="method"), inherited=True)
        self.use_index([original, *copies, lone])
        self.assertEqual(result_titles(search_apple_docs("sheet", summary_mode=True)), ["sheet(isPresented:content:)"])
        self.assertEqual(result_titles(search_apple_docs("tint", summary_mode=True)), ["tint(_:)"])
        result = search_apple_docs("sheet", framework="CareKit/CareKitUI", summary_mode=True)
        self.assertEqual(result_titles(result), ["sheet(isPresented:content:)"] * 2)
        self.assertEqual(re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE), [c["file_path"] for c in copies])


class TestTitleWords(ToolTestCase):
    """A multi-word query no name boost applies to prefers the pages whose title holds its words."""

    def test_title_words_share(self) -> None:
        share = apple_docs_mcp.title_words_share
        self.assertEqual(share("Tab bars", "tab bar design guidelines"), 0.5)
        self.assertEqual(share("TimelineProvider", "timeline provider"), 1.0)
        self.assertEqual(share("Requesting authorization", "request authorization"), 1.0)
        # Stop words aren't counted; a one-word query has no share; short words never match
        self.assertEqual(share("Keychain", "the keychain"), 0.0)
        self.assertEqual(share("Core ML", "core ml"), 0.5)
        boost = apple_docs_mcp.title_words_boost
        # A symbol by its name only, not its argument labels
        method = {"title": "application(_:didRegisterForRemoteNotificationsWithDeviceToken:)",
                  "api_name": "application", "kind": "method"}
        self.assertEqual(boost(method, "remote notifications device token"), 0.0)
        article = {"title": "Tab bars", "kind": "article"}
        self.assertEqual(boost(article, "tab bar design guidelines"), apple_docs_mcp.TITLE_WORDS_BOOST / 2)
        self.assertEqual(boost(article, "tab view design guidelines"), 0.0)

    def test_the_page_titled_with_the_words_comes_first(self) -> None:
        notes = dict(symbol_doc("documentation/Safari-Release-Notes/web-inspector.md", "Web Inspector",
                                "Safari-Release-Notes", kind="article", rank=0.98), content="tab bar design guidelines")
        tabs = dict(symbol_doc("documentation/HIG/tab-bars.md", "Tab bars", "HIG", kind="article", rank=0.95),
                    content="tab bar design guidelines")
        self.use_index([notes, tabs])
        self.assertEqual(result_titles(search_apple_docs("tab bar design guidelines", summary_mode=True)),
                         ["Tab bars", "Web Inspector"])


    def test_a_question_naming_a_framework_finds_its_page(self) -> None:
        other = dict(symbol_doc("documentation/StoreKit/appstore/presentmultiseatdatasharingconsentsheet.md",
                                "presentMultiSeatDataSharingConsentSheet(from:originalTransactionID:)", "StoreKit",
                                kind="method", rank=0.96595), content="present sheet SwiftUI")
        sheet = dict(symbol_doc("documentation/SwiftUI/view/sheet(ispresented,ondismiss,content).md",
                                "sheet(isPresented:onDismiss:content:)", "SwiftUI", kind="method", rank=0.956695),
                     content="present sheet SwiftUI")
        self.use_index([other, sheet])
        result = search_apple_docs("How do I present a sheet in SwiftUI?", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "sheet(isPresented:onDismiss:content:)")

    def test_a_product_name_is_not_taken_for_a_member(self) -> None:
        member = dict(symbol_doc("documentation/Intents/inpersonhandlelabel/iphone.md", "iPhone", "Intents",
                                 kind="property", rank=0.5), content="iPhone Duo")
        article = dict(symbol_doc("documentation/HIG/designing-for-iphone-duo.md", "Designing for iPhone Duo", "HIG",
                                  kind="article", rank=0.998677), content="iPhone Duo")
        switch = symbol_doc("documentation/HIG/iphone-quick-switch.md", "iPhone quick switch", "HIG", kind="article")
        self.use_index([member, article, switch])
        self.assertEqual(result_titles(search_apple_docs("iPhone Duo", summary_mode=True)),
                         ["Designing for iPhone Duo", "iPhone"])
        info = [dict(symbol_doc(f"documentation/{framework}/{owner}/userinfo.md", "userInfo", framework, kind="property",
                                rank=0.5), content="notification userInfo")
                for framework, owner in (("Foundation", "nsnotification"), ("Foundation", "nserror"))]
        keys = dict(symbol_doc("documentation/Foundation/nserror-userinfo-dictionary-keys.md",
                               "NSError userInfo Dictionary Keys", "Foundation", kind="collection", rank=0.9),
                    content="notification userInfo")
        self.use_index([keys, *info])
        self.assertEqual(result_titles(search_apple_docs("notification userInfo", summary_mode=True))[0], "userInfo")
        reference = dict(symbol_doc("documentation/TVML/keyboardtype.md", "keyboardType", "TVML", kind="article",
                                    rank=0.4), content="keyboardType decimalPad")
        keyboard = dict(symbol_doc("documentation/UIKit/uitextinputtraits/keyboardtype.md", "keyboardType", "UIKit",
                                   kind="property", rank=0.5), content="keyboardType decimalPad")
        other = dict(symbol_doc("documentation/UIKit/uikeyboardtype.md", "UIKeyboardType", "UIKit", kind="enum",
                                rank=0.9), content="keyboardType decimalPad")
        self.use_index([other, reference, keyboard])
        self.assertEqual(result_titles(search_apple_docs("keyboardType decimalPad", summary_mode=True))[0],
                         "keyboardType")

    def test_a_plural_finds_what_the_framework_named_calls_so(self) -> None:
        notes = dict(symbol_doc("documentation/SwiftUI/release-notes.md", "Release notes", "SwiftUI", kind="article", rank=0.9),
                     content="SwiftUI sheets")
        sheet = symbol_doc("documentation/SwiftUI/view/sheet(ispresented,ondismiss,content).md",
                           "sheet(isPresented:onDismiss:content:)", "SwiftUI", kind="method")
        other = symbol_doc("documentation/PassKit/sheet.md", "sheet(_:)", "PassKit", kind="method")
        window = dict(symbol_doc("documentation/AppKit/nswindow.md", "NSWindow", "AppKit"), api_name_unprefixed="Window")
        method = symbol_doc("documentation/AppKit/nsview/window.md", "window(for:)", "AppKit", kind="method")
        self.use_index([notes, sheet, other, window, method])
        self.assertEqual(result_titles(search_apple_docs("SwiftUI sheets", summary_mode=True)),
                         ["sheet(isPresented:onDismiss:content:)", "Release notes"])
        for query, framework in (("AppKit windows", ""), ("windows", "AppKit")):
            self.assertEqual(result_titles(search_apple_docs(query, framework=framework, summary_mode=True)), ["NSWindow"])

    def test_a_query_of_made_up_names_sends_few_searches(self) -> None:
        index = self.use_index([symbol_doc("documentation/UIKit/uibutton.md", "UIButton")])
        search_apple_docs(" ".join(f"{one}{two}" for one in "abcdefgh" for two in "ABCDEFGHIJ"), summary_mode=True)
        self.assertLess(len(index.searches), 12)


class TestExpandCalls(ToolTestCase):
    """expand_result opens the page a call names, as search_apple_docs lists it."""

    def test_a_call_opens_its_page(self) -> None:
        view = symbol_doc("documentation/SwiftUI/view.md", "View", "SwiftUI", kind="protocol")
        old = dict(symbol_doc("documentation/SwiftUI/view/onchange(of,perform).md", "onChange(of:perform:)", "SwiftUI",
                              kind="method"), deprecated=True)
        new = symbol_doc("documentation/SwiftUI/view/onchange(of,initial,_).md", "onChange(of:initial:_:)", "SwiftUI",
                         kind="method")
        image = symbol_doc("documentation/UIKit/uiimage.md", "UIImage", "UIKit")
        named = symbol_doc("documentation/UIKit/uiimage/init(systemname).md", "init(systemName:)", "UIKit",
                           kind="initializer", api_name="init")
        copy = dict(symbol_doc("documentation/SPI/CareKit/CareKitUI/card/onchange(of,initial,_).md",
                               "onChange(of:initial:_:)", "CareKit/CareKitUI", kind="method"), inherited=True)
        self.use_index([view, old, new, copy, image, named])
        for name, title in (("View.onChange(of:)", "onChange(of:initial:_:)"), ("onChange(of:)", "onChange(of:initial:_:)"),
                            ("UIImage(systemName:)", "init(systemName:)")):
            self.assertIn(f"# {title}", expand_result(name), name)
        self.assertNotIn("CareKit", expand_result("onChange(of:)"))
        self.assertIn("not found", expand_result("View.onChange(nothing:)"))


class TestParts(ToolTestCase):
    """A result from a page in several parts shows the part that best matches the query."""

    def test_the_part_holding_the_other_words(self) -> None:
        pieces = ["# App Review Guidelines\n\n1 Safety\n", "## 3.1.1 In-App Purchase\n\nreview guidelines purchase\n",
                  "## 5 Legal\n\nreview guidelines purchase\n"]
        chunks = page_documents("documentation/App-Store/app-review-guidelines.md", pieces,
                                title="App Review Guidelines", framework="App-Store")
        # Meilisearch scores parts 2 and 3 alike (to 0.01: every part has the title's words)
        # and keeps part 3 (in a summary, only its part number changes)
        chunks = [dict(chunk, _rankingScore=[0.5, 0.999, 0.998][chunk["chunk_index"]]) for chunk in chunks]
        index = self.use_index([chunks[2], chunks[1], chunks[0]])
        result = search_apple_docs("review guidelines purchase", summary_mode=True)
        # Part 2 matches the word the title doesn't hold best
        self.assertIn("| Part 2 of 3", result)
        part_searches = [(s["q"], s["limit"]) for s in index.searches if s.get("filter", "").startswith("file_path =")]
        self.assertEqual(part_searches, [("review guidelines purchase", 3), ("purchase", 3)])
        # Both part searches are one request
        self.assertEqual([[q["q"] for q in request] for request in index.multi_searches
                          if request[0].get("filter", "").startswith("file_path =")],
                         [["review guidelines purchase", "purchase"]])
        # Only the title's words: nothing tells the parts apart, Meilisearch's stays
        index.searches.clear()
        self.assertIn("| Part 3 of 3", search_apple_docs("review guidelines", summary_mode=True))
        self.assertFalse([s for s in index.searches if s.get("filter", "").startswith("file_path =")])
        # The parts' scores only are searched; in full, the chosen part's content is
        # fetched by its id
        index.searches.clear()
        index.fetches.clear()
        result = search_apple_docs("review guidelines purchase")
        self.assertIn("| Part 2 of 3", result)
        self.assertIn("## 3.1.1 In-App Purchase", result)
        self.assertEqual([s["attributesToRetrieve"] for s in index.searches
                          if s.get("filter", "").startswith("file_path =")], [["chunk_index", "id"]] * 2)
        self.assertEqual(index.fetches, [{"ids": [chunks[1]["id"]], "fields": ["content", "chunk_index"]}])
        # A part scored clearly better stays
        chunks[2]["_rankingScore"] = 1.0
        chunks[1]["_rankingScore"] = 0.9
        self.assertIn("| Part 3 of 3", search_apple_docs("review guidelines purchase", summary_mode=True))
        self.assertEqual(apple_docs_mcp.part_label(chunks[1]), "Part 2 of 3")

    def test_only_a_result_written_out_chooses_its_part(self) -> None:
        # Each of 5 long pages would cost two searches; a budget that holds one result
        # searches the parts of the results written (the first, and the one that didn't fit)
        documents = []
        for page in range(5):
            pieces = [f"# Guide {page}\n\nguide intro\n", "## B\n\nguide purchase " + "x " * 3000 + "\n"]
            documents += page_documents(f"documentation/App-Store/guide{page}.md", pieces, title=f"Guide {page}",
                                        framework="App-Store")
        index = self.use_index(documents)
        search_apple_docs("guide purchase", token_budget=1000)
        part_paths = {s["filter"] for s in index.searches if s.get("filter", "").startswith("file_path =")}
        self.assertLessEqual(len(part_paths), 2)


class TestUnprefixedNames(ToolTestCase):
    """Within a framework, a type is found by its name without its prefix."""

    def test_a_prefixed_type_by_its_name(self) -> None:
        traits = [dict(symbol_doc(f"documentation/UIKit/uiaccessibilitytraits{i}/button.md", "button", "UIKit",
                                  kind="property"), content="Button") for i in range(3)]
        uibutton = dict(symbol_doc("documentation/UIKit/uibutton.md", "UIButton", "UIKit", rank=0.5),
                        api_name_unprefixed="Button", content="A control")
        swiftui = dict(symbol_doc("documentation/SwiftUI/button.md", "Button", "SwiftUI", kind="struct"),
                       content="Button")
        index = self.use_index(traits + [uibutton, swiftui])
        result = search_apple_docs("Button", framework="UIKit", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "UIButton")
        self.assertIn("## 1. UIButton (95%)", result)
        self.assertIn(("", f'framework = "UIKit" AND api_name_unprefixed IN ["Button"] AND '
                           f'{apple_docs_mcp.TYPE_KINDS_FILTER}'),
                      [(s["q"], s.get("filter")) for s in index.searches])
        # A framework the query names, the name typed as words too
        device = dict(symbol_doc("documentation/Metal/mtldevice.md", "MTLDevice", "Metal", kind="protocol", rank=0.5),
                      api_name_unprefixed="Device", content="GPU")
        properties = [dict(symbol_doc(f"documentation/Metal/mtlbuffer{i}/device.md", "device", "Metal",
                                      kind="property", rank=0.9), content="Metal device") for i in range(3)]
        recognizer = dict(symbol_doc("documentation/Speech/sfspeechrecognizer.md", "SFSpeechRecognizer", "Speech",
                                     rank=0.5), api_name_unprefixed="SpeechRecognizer", content="speech")
        self.use_index(properties + [device, recognizer])
        self.assertEqual(result_titles(search_apple_docs("Metal device", summary_mode=True))[0], "MTLDevice")
        self.assertEqual(result_titles(search_apple_docs("Speech recognizer", summary_mode=True))[0],
                         "SFSpeechRecognizer")
        # Without a framework, or with an index built before the field, nothing is looked up
        index = self.use_index(traits + [uibutton, swiftui])
        search_apple_docs("Button", summary_mode=True)
        with patch.object(apple_docs_mcp, "filterable_attributes", lambda: ["framework", "api_name"]):
            search_apple_docs("Button", framework="UIKit", summary_mode=True)
        self.assertFalse([s for s in index.searches if "api_name_unprefixed" in s.get("filter", "")])

    def test_a_spoken_name_without_a_framework(self) -> None:
        # 'table view delegate' spells UITableViewDelegate and NSTableViewDelegate, whichever
        # framework: no framework is given or named, so every one is searched
        uikit = dict(symbol_doc("documentation/UIKit/uitableviewdelegate.md", "UITableViewDelegate", "UIKit",
                                kind="protocol", rank=0.5), api_name_unprefixed="TableViewDelegate")
        appkit = dict(symbol_doc("documentation/AppKit/nstableviewdelegate.md", "NSTableViewDelegate", "AppKit",
                                 kind="protocol", rank=0.5), api_name_unprefixed="TableViewDelegate")
        members = [dict(symbol_doc(f"documentation/UIKit/uitableviewcontroller/tableview{i}.md", f"tableView{i}",
                                   kind="method", rank=0.9), content="table view delegate") for i in range(3)]
        index = self.use_index(members + [uikit, appkit])
        result = search_apple_docs("table view delegate", summary_mode=True)
        self.assertEqual(sorted(result_titles(result)[:2]), ["NSTableViewDelegate", "UITableViewDelegate"])
        self.assertIn("(95%)", result)
        self.assertIn(("", 'api_name_unprefixed IN ["tableviewdelegate"] AND ' + apple_docs_mcp.TYPE_KINDS_FILTER),
                      [(s["q"], s.get("filter")) for s in index.searches])
        # The pages the words spell and the types named after a prefix are looked up in one
        # request (and each only once)
        self.assertEqual([[q["q"] for q in request] for request in index.multi_searches],
                         [["tableviewdelegate", ""]])
        self.assertEqual(len([s for s in index.searches if "api_name_unprefixed" in s.get("filter", "")]), 1)
        # A failing request fails the search as a failing search does
        with patch.object(index, "multi_search", side_effect=Exception("invalid filter")), \
                self.assertRaises(apple_docs_mcp.ToolError):
            search_apple_docs("table view delegate", summary_mode=True)
        # A name of one word is no spoken name: no lookup without a framework
        index.searches.clear()
        search_apple_docs("Delegate", summary_mode=True)
        self.assertFalse([s for s in index.searches if "api_name_unprefixed" in s.get("filter", "")])

    def test_a_name_the_named_framework_has_no_page_for(self) -> None:
        # 'container' is a framework's name, which has no page 'persistent container'; the
        # name is a type of another framework
        persistent = dict(symbol_doc("documentation/CoreData/nspersistentcontainer.md", "NSPersistentContainer",
                                     "CoreData", kind="class", rank=0.5), api_name_unprefixed="PersistentContainer")
        members = [dict(symbol_doc(f"documentation/CoreData/nspersistentstore{i}/persistentcontainer.md",
                                   f"persistentContainer{i}", "CoreData", kind="property", rank=0.9),
                        content="persistent container") for i in range(3)]
        framework = symbol_doc("documentation/container/container.md", "container", "container", kind="module")
        self.use_index(members + [persistent, framework])
        self.assertEqual(result_titles(search_apple_docs("persistent container", summary_mode=True))[0],
                         "NSPersistentContainer")
        # With a framework the parameter gives, a word of the query that names another one
        # ('container') doesn't leave the lookups with no pages: the parameter's framework applies
        self.assertEqual(result_titles(search_apple_docs("persistent container", framework="CoreData",
                                                         summary_mode=True))[0], "NSPersistentContainer")

    def test_a_lowercase_name_ranks_its_types_first(self) -> None:
        # 'Metal device': the query's framework word scores the device properties of
        # Metal's types above the type found without its prefix; a name in lower case says
        # nothing about case or prefix, so the type ranks level with them, and the more
        # general page comes first
        properties = [dict(symbol_doc(f"documentation/Metal/mtlbuffer{i}/device.md", "device", "Metal",
                                      kind="property"), content="Metal device") for i in range(3)]
        device = dict(symbol_doc("documentation/Metal/mtldevice.md", "MTLDevice", "Metal", kind="protocol", rank=0.5),
                      api_name_unprefixed="Device", content="GPU")
        self.use_index(properties + [device])
        result = search_apple_docs("Metal device", summary_mode=True)
        self.assertEqual(result_titles(result), ["MTLDevice", "device", "device", "device"])
        self.assertIn("## 1. MTLDevice (100%)", result)
        # The same for a type titled with the name, and the one named so after a prefix
        # comes after it (a longer path): 'Foundation url' -> URL, then NSURL
        properties = [dict(symbol_doc(f"documentation/Foundation/urlrequest{i}/url.md", "url", "Foundation",
                                      kind="property"), content="Foundation url") for i in range(3)]
        url = dict(symbol_doc("documentation/Foundation/url.md", "URL", "Foundation", kind="struct", rank=0.6),
                   content="url")
        nsurl = dict(symbol_doc("documentation/Foundation/nsurl.md", "NSURL", "Foundation", rank=0.5),
                     api_name_unprefixed="URL", content="An object")
        self.use_index(properties + [url, nsurl])
        self.assertEqual(result_titles(search_apple_docs("Foundation url", summary_mode=True))[:3],
                         ["URL", "NSURL", "url"])
        # A name with a capital asks for that case: nothing is raised
        hits = [dict(device, _relevance=0.95, _unprefixed=True), dict(properties[0], title="Device", _relevance=1.0)]
        apple_docs_mcp.level_types(hits, "Device", "Metal Device")
        self.assertEqual([hit["_relevance"] for hit in hits], [0.95, 1.0])
        apple_docs_mcp.level_types(hits, "", "Metal device")
        self.assertEqual(hits[0]["_relevance"], 0.95)
        # A raised type goes before the pages it ties with, though a page at the
        # framework's root has a shorter path (AppKit's 'Color' API collection)
        collection = dict(symbol_doc("documentation/AppKit/color.md", "Color", "AppKit", kind="collection"),
                          content="AppKit color")
        nscolor = dict(symbol_doc("documentation/AppKit/nscolor.md", "NSColor", "AppKit", rank=0.5),
                       api_name_unprefixed="Color", content="An object")
        self.use_index([collection, nscolor])
        result = search_apple_docs("AppKit color", summary_mode=True)
        self.assertEqual(result_titles(result), ["NSColor", "Color"])
        self.assertIn("## 1. NSColor (100%)", result)
        # A name written '@name' asks for the kinds it can be: no leveling
        self.use_index(properties + [url, nsurl])
        with patch.object(apple_docs_mcp, "level_types", wraps=apple_docs_mcp.level_types) as level:
            search_apple_docs("Foundation @url", summary_mode=True)
            search_apple_docs("Foundation url", summary_mode=True)
        self.assertEqual([call.args[1] for call in level.call_args_list], ["", "url"])

    def test_words_before_the_last_in_the_singular(self) -> None:
        # 'Contacts store': the framework is named in the plural, its types in the singular
        singular = apple_docs_mcp.singular_compound
        self.assertEqual(singular(["Contacts", "store"]), "Contactstore")
        self.assertEqual(singular(["Photos", "library", "items"]), "Photolibraryitems")
        self.assertEqual(singular(["Class", "store"]), "")  # 'ss' is no plural
        self.assertEqual(singular(["ios", "store"]), "")  # nor a word of three letters
        self.assertEqual(singular(["stores"]), "")
        self.assertEqual(singular(["CONTACTS", "store"]), "CONTACTstore")  # in any case
        # (Top matches that were cut, so the results name what joined them)
        stores = [dict(symbol_doc(f"documentation/Contacts/saving-contacts-{i}.md", f"Saving contacts {i}",
                                  "Contacts", kind="article", rank=0.9), content="Contacts store") for i in range(100)]
        store = dict(symbol_doc("documentation/Contacts/cncontactstore.md", "CNContactStore", "Contacts", rank=0.3),
                     api_name_unprefixed="ContactStore", content="An object")
        index = self.use_index(stores + [store])
        result = search_apple_docs("Contacts store", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "CNContactStore")
        # The note names what the type matched, in its own spelling
        self.assertIn("and the types named 'ContactStore' after a prefix)", result)
        # Only a type named so without its prefix ranks level with the pages titled with
        # the word: CNContactStore isn't named 'store'
        hits = [dict(store, _unprefixed="ContactStore", _relevance=0.95),
                dict(symbol_doc("documentation/Contacts/cnsaverequest/store.md", "store", "Contacts",
                                kind="property"), _relevance=1.0)]
        apple_docs_mcp.level_types(hits, "store", "Contacts store")
        self.assertEqual([hit["_relevance"] for hit in hits], [0.95, 1.0])
        self.assertIn(("", 'framework IN ["Contacts"] AND api_name_unprefixed IN ["store", "Contactsstore", '
                           f'"Contactstore"] AND {apple_docs_mcp.TYPE_KINDS_FILTER}'),
                      [(s["q"], s.get("filter")) for s in index.searches])

    def test_a_failed_read_is_retried_later_and_logged_once(self) -> None:
        client = MagicMock()
        client.index.return_value.get_filterable_attributes.side_effect = Exception("unavailable")
        now = [1000.0]
        with patch.object(apple_docs_mcp, "meili_client", client), \
                patch.object(apple_docs_mcp, "_filterable_cache", None), \
                patch.object(apple_docs_mcp, "_filterable_retry_at", 0.0), \
                patch.object(apple_docs_mcp, "_filterable_failing", False), \
                patch.object(apple_docs_mcp, "ensure_meilisearch_connection", lambda: True), \
                patch.object(apple_docs_mcp.time, "time", lambda: now[0]), \
                self.assertLogs(apple_docs_mcp.logger, "ERROR") as logs:
            for _ in range(5):
                self.assertEqual(apple_docs_mcp.filterable_attributes(), [])
            calls = client.index.return_value.get_filterable_attributes.call_count
            now[0] += apple_docs_mcp.FILTERABLE_RETRY_SECONDS + 1
            self.assertEqual(apple_docs_mcp.filterable_attributes(), [])
            self.assertEqual(client.index.return_value.get_filterable_attributes.call_count, calls + 1)
            # Read again once it answers
            client.index.return_value.get_filterable_attributes.side_effect = None
            client.index.return_value.get_filterable_attributes.return_value = ["framework"]
            now[0] += apple_docs_mcp.FILTERABLE_RETRY_SECONDS + 1
            self.assertEqual(apple_docs_mcp.filterable_attributes(), ["framework"])
        self.assertEqual(calls, 1)
        self.assertEqual(len([line for line in logs.output if "filterable attributes" in line]), 1)

    def test_filterable_attributes_are_read_once_per_ttl(self) -> None:
        client = MagicMock()
        client.index.return_value.get_filterable_attributes.return_value = [
            "framework", {"attributePatterns": ["api_name_unprefixed"], "features": {}}]
        with patch.object(apple_docs_mcp, "meili_client", client), \
                patch.object(apple_docs_mcp, "_filterable_cache", None), \
                patch.object(apple_docs_mcp, "ensure_meilisearch_connection", lambda: True):
            self.assertEqual(apple_docs_mcp.filterable_attributes(), ["framework", "api_name_unprefixed"])
            self.assertEqual(apple_docs_mcp.filterable_attributes(), ["framework", "api_name_unprefixed"])
        self.assertEqual(client.index.return_value.get_filterable_attributes.call_count, 1)


class TestPreferredOverloads(ToolTestCase):
    """A link or path to an overload with no page of its own leads to its group's page."""

    def test_without_disambiguation(self) -> None:
        strip = apple_docs_mcp.without_disambiguation
        self.assertEqual(strip("documentation/SwiftUI/text/init(_)-1a4oh.md"), "documentation/SwiftUI/text/init(_).md")
        self.assertEqual(strip("../view/alert(_,ispresented,actions)-8584l.md"),
                         "../view/alert(_,ispresented,actions).md")
        self.assertEqual(strip("documentation/SwiftUI/view/frame-2ifgd.md"), "documentation/SwiftUI/view/frame.md")
        # A function's hash may be all letters; an article's last word isn't a hash
        self.assertEqual(strip("text/init(_)-abcde.md"), "text/init(_).md")
        for path in ("documentation/HIG/tab-bars.md", "button/init-action-label.md", "x/init(_)-1a4oh7x.md",
                     "documentation/coreservices/api-1536247-s64div.md", "documentation/SwiftUI/text.md"):
            self.assertEqual(strip(path), path)

    def test_a_link_to_an_overload_leads_to_its_group_page(self) -> None:
        self.use_docs(["documentation/SwiftUI/text/init(_).md", "documentation/SwiftUI/text.md"])
        hints = apple_docs_mcp.transform_internal_links
        page = "documentation/SwiftUI/text.md"
        self.assertEqual(hints("[init(_:)](text/init%28_%29-9d1g4.md)", page),
                         "init(_:) (-> expand_result: documentation/SwiftUI/text/init(_).md)")
        # No page without the suffix either: a search, without the hash
        self.assertEqual(hints("[font(_:)](text/font%28_%29-9d1g4.md)", page), "font(_:) (-> search: text font(_))")
        self.assertEqual(hints("[Tab bars](../hig/tab-bars.md)", page), "Tab bars (-> search: hig tab bars)")

    def test_expand_result_shows_the_group_page(self) -> None:
        group = symbol_doc("documentation/SwiftUI/text/init(_).md", "init(_:)", "SwiftUI", kind="init",
                           api_name="init")
        self.use_index([group])
        result = expand_result("documentation/SwiftUI/text/init(_)-1a4oh.md")
        self.assertTrue(result.startswith("# init(_:)\n"))
        self.assertIn("`documentation/SwiftUI/text/init(_)-1a4oh.md` is not in the docs (an overload with no page "
                      "of its own): showing `documentation/SwiftUI/text/init(_).md`", result)
        self.assertEqual(expand_result("documentation/SwiftUI/text/font(_)-1a4oh.md"),
                         "File not found: documentation/SwiftUI/text/font(_)-1a4oh.md")


class TestWordsTheDocsLack(ToolTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.use_index([
            symbol_doc("documentation/DeviceManagement/networkdnsproxy.md", "NetworkDNSProxy", "DeviceManagement"),
            symbol_doc("documentation/DeviceManagement/graphstate.md", "The graph migration state", "DeviceManagement")])

    def test_a_word_no_page_has_does_not_hide_the_pages_the_others_name(self) -> None:
        result = search_apple_docs("NetworkContentFilter NetworkDNSProxy", framework="DeviceManagement")
        self.assertIn("No match for 'NetworkContentFilter': results for 'NetworkDNSProxy'", result)
        self.assertIn("## 1. NetworkDNSProxy (100%)", result)

    def test_words_after_one_no_page_has_still_count(self) -> None:
        self.use_index([dict(symbol_doc(f"documentation/Speech/{name}.md", name, "Speech", rank=rank), content=content)
                        for name, rank, content in (("SpeechAnalyzer", 0.1, "SpeechAnalyzer modelRetained prepare"),
                                                    ("Preparing", 0.9, "SpeechAnalyzer prepare"))])
        with patch.object(apple_docs_mcp, "held_words", lambda words, filters: [w for w in words if w != "modelRetained"]):
            result = search_apple_docs("SpeechAnalyzer modelRetained prepare", summary_mode=True)
        self.assertIn("No match for 'modelRetained': results for 'SpeechAnalyzer prepare'", result)
        self.assertIn("Preparing", result_titles(result))

    def test_a_name_no_page_has_is_searched_as_its_words(self) -> None:
        result = search_apple_docs("GraphMigrationState")
        self.assertIn("No match for 'GraphMigrationState': results for 'graph migration state'", result)
        self.assertIn("## 1. The graph migration state", result)
        result = search_apple_docs("NetworkDNSProxyConfigState")
        self.assertIn("No match for 'NetworkDNSProxyConfigState': results for 'NetworkDNSProxy'", result)

    def test_nothing_is_found_for_words_the_docs_lack(self) -> None:
        for query in ("xyzzy", "XyzzyState", "how does the xyzzy"):
            self.assertTrue(search_apple_docs(query).startswith(f"No results found for '{query}'"), query)


class TestNamedIdentifiers(ToolTestCase):
    """An identifier typed in a query, a pasted declaration, a bare call or a member after its type."""

    def test_every_name_typed_is_found_even_on_a_page_that_lacks_the_others(self) -> None:
        container = dict(symbol_doc("documentation/SwiftUI/glasseffectcontainer.md", "GlassEffectContainer", "SwiftUI", rank=0.4),
                         content="GlassEffectContainer scrollEdgeEffectStyle")
        style = symbol_doc("documentation/SwiftUI/view/scrolledgeeffectstyle(_,for).md", "scrollEdgeEffectStyle(_:for:)",
                           "SwiftUI", kind="method")
        self.use_index([container, style])
        result = search_apple_docs("GlassEffectContainer scrollEdgeEffectStyle", summary_mode=True)
        self.assertEqual(set(result_titles(result)), {"GlassEffectContainer", "scrollEdgeEffectStyle(_:for:)"})

    def test_a_member_typed_in_its_own_case_goes_before_a_type_in_another(self) -> None:
        self.use_index([symbol_doc("documentation/SwiftUI/scrolledgeeffectstyle.md", "ScrollEdgeEffectStyle", "SwiftUI", kind="struct"),
                        symbol_doc("documentation/SwiftUI/view/scrolledgeeffectstyle(_,for).md", "scrollEdgeEffectStyle(_:for:)",
                                   "SwiftUI", kind="method")])
        result = search_apple_docs("scrollEdgeEffectStyle", summary_mode=True)
        self.assertEqual(result_titles(result), ["scrollEdgeEffectStyle(_:for:)", "ScrollEdgeEffectStyle"])

    def test_members_named_after_their_type_in_a_longer_query_follow_it(self) -> None:
        query = "UIApplication.State inactive interruption app not receiving events"
        state = dict(symbol_doc("documentation/UIKit/uiapplication/state.md", "UIApplication.State", kind="enum", rank=0.5,
                                api_name="State"), content=f"{query} UIApplication State")
        delegate = dict(symbol_doc("documentation/UIKit/uiapplicationdelegate/resign.md", "applicationWillResignActive(_:)",
                                   kind="method", rank=0.9), content=query)
        inactive = symbol_doc("documentation/UIKit/uiapplication/state/inactive.md", "UIApplication.State.inactive",
                              kind="case", api_name="inactive")
        elsewhere = symbol_doc("documentation/AVKit/player/inactive.md", "inactive", "AVKit", kind="case")
        self.use_index([delegate, state, inactive, elsewhere])
        self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True)),
                         ["UIApplication.State", "UIApplication.State.inactive", "applicationWillResignActive(_:)"])

    def test_an_article_whose_whole_title_is_typed_goes_first(self) -> None:
        query = "Testing notifications using the Push Notification Console payload device token"
        self.use_index([dict(symbol_doc(f"documentation/{path}.md", title, path.split("/")[0], kind="article", rank=rank), content=query)
                        for path, title, rank in (("Xcode-Release-Notes/xcode-11_4", "Xcode 11.4 Release Notes", 0.99),
                                                  ("UserNotifications/testing", "Testing notifications using the Push Notification Console", 0.7))])
        self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True))[0],
                         "Testing notifications using the Push Notification Console")

    def test_a_typed_identifier_ranks_as_a_full_match_even_when_the_top_matches_missed_it(self) -> None:
        article = dict(symbol_doc("documentation/SwiftUI/migrating.md", "Migrating navigation", "SwiftUI",
                                  kind="article", rank=0.5), content="replacement for NavigationView layoutSubviews")
        view = symbol_doc("documentation/SwiftUI/navigationview.md", "NavigationView", "SwiftUI", kind="struct", rank=0.1)
        member = symbol_doc("documentation/UIKit/uiview/layoutsubviews().md", "layoutSubviews()", "UIKit",
                            kind="method", rank=0.1, api_name="layoutSubviews")
        index = self.use_index([article, view, member])
        # Not in the top matches (they hold none of the query as a phrase), found by its name
        result = search_apple_docs("replacement for NavigationView", summary_mode=True)
        self.assertEqual(result_titles(result), ["NavigationView", "Migrating navigation"])
        # A member too, and in the same request as the spelled name's other lookups
        index.multi_searches.clear()
        result = search_apple_docs("view update cycle layoutSubviews", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "layoutSubviews()")
        self.assertIn("api_name IN", json.dumps(index.multi_searches))
        # A name typed in lower case is no identifier: nothing is looked up
        index.searches.clear()
        search_apple_docs("replacement for navigationview", summary_mode=True)
        self.assertEqual([s for s in index.searches if "api_name IN" in s.get("filter", "")], [])

    def test_a_platforms_name_is_no_page_named_by_the_query(self) -> None:
        article = dict(symbol_doc("documentation/WidgetKit/complications.md", "Migrating complications", "WidgetKit",
                                  kind="article", rank=0.9), content="complications watchOS")
        platform = dict(symbol_doc("documentation/Updates/watchos.md", "watchOS", "Updates", kind="struct", rank=0.3),
                        content="complications watchOS")
        self.use_index([platform, article])
        self.assertEqual(result_titles(search_apple_docs("complications watchOS", summary_mode=True))[0],
                         "Migrating complications")

    def test_a_version_or_platform_in_a_title_counts_as_typed(self) -> None:
        for query, first, others in (
                ("iOS 26.2 release notes", "iOS & iPadOS 26.2 Release Notes",
                 ("Safari 26.2 Release Notes", "iOS & iPadOS 26.4 Release Notes", "iOS & iPadOS 26.20 Release Notes")),
                ("iOS 26 release notes", "iOS & iPadOS 26 Release Notes", ("iOS & iPadOS 26.2 Release Notes", "Xcode 26 Release Notes"))):
            with self.subTest(query):
                self.use_index([dict(symbol_doc(f"documentation/Notes/{number}.md", title, "Notes", "article", 0.99 if number else 0.985),
                                     content=query) for number, title in enumerate((first, *others))])
                self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True))[0], first)

    def test_a_title_with_the_name_but_another_version_gets_no_boost(self) -> None:
        right = dict(symbol_doc("documentation/Security/tlsv13.md", "tls_protocol_version_t.TLSv13", "Security", "case", 0.985), content="TLS 1.3")
        other = dict(symbol_doc("documentation/WiFi/tls10.md", "tls10", "WiFi", "case", 0.97), content="TLS 1.3")
        self.use_index([right, other])
        self.assertEqual(result_titles(search_apple_docs("TLS 1.3", summary_mode=True))[0], right["title"])

    def test_the_words_of_an_acronym_prefixed_title_count(self) -> None:
        picker = dict(symbol_doc("documentation/UIKit/uidocumentpickerviewcontroller.md", "UIDocumentPickerViewController",
                                 kind="class", rank=0.5), content="document picker")
        article = dict(symbol_doc("documentation/Files/files.md", "Files", "Files", kind="article", rank=0.54),
                       content="document picker")
        self.use_index([article, picker])
        self.assertEqual(result_titles(search_apple_docs("document picker", summary_mode=True))[0],
                         "UIDocumentPickerViewController")

    def test_a_pasted_declaration_is_searched_as_its_selector(self) -> None:
        init = symbol_doc("documentation/Swift/decodable/init(from).md", "init(from:)", "Swift", kind="init", api_name="init")
        cell = symbol_doc("documentation/UIKit/uitableviewdatasource/tableview(_,cellforrowat).md",
                          "tableView(_:cellForRowAt:)", "UIKit", kind="method", api_name="tableView")
        coder = symbol_doc("documentation/UIKit/uiview/init(coder).md", "init(coder:)", "UIKit", kind="init", api_name="init")
        index = self.use_index([init, cell, coder])
        for typed, selector in (("init(from decoder: Decoder)", "init(from:)"),
                                ("required init?(coder: NSCoder)", "init(coder:)"),
                                ("func tableView(_ tableView: UITableView, cellForRowAt indexPath: IndexPath) -> UITableViewCell",
                                 "tableView(_:cellForRowAt:)")):
            index.searches.clear()
            result = search_apple_docs(typed, summary_mode=True)
            self.assertEqual(name_searches(index)[0]["q"], selector)
            # The reply names the query as typed (as for a '#selector(...)')
            self.assertEqual(result.splitlines()[0], f"Search Results: {typed}")
        # A call with arguments, or a capitalised word before the declaration, is no declaration
        for typed in ("init(x)", "UIView init(from decoder: Decoder)", "init(from decoder: Decoder) Codable",
                      "func tableView(_ tableView: UITableView) -> UITableViewCell returns the wrong cell"):
            index.searches.clear()
            search_apple_docs(typed, summary_mode=True)
            self.assertEqual(name_searches(index)[0]["q"], typed)

    def test_a_bare_call_finds_the_pages_with_more_labels(self) -> None:
        def page(title: str, deprecated: bool = False, rank: float = 0.3) -> Dict[str, Any]:
            return dict(symbol_doc(f"documentation/SwiftUI/view/{title}.md", title, "SwiftUI", kind="method",
                                   rank=rank, api_name=title.split("(")[0]), deprecated=deprecated, content="of")
        old, new = page("onChange(of:perform:)", True), page("onChange(of:initial:_:)")
        other = page("onChange(of:value:)", rank=0.9)
        unrelated = page("onChange(initial:)")
        # (View's page: the type the member call looks under)
        view = symbol_doc("documentation/SwiftUI/view.md", "View", "SwiftUI", kind="protocol", rank=0.1)
        overlay = page("overlay(alignment:content:)")
        # A page of that name with more rank but no label of the call
        others = dict(page("overlay(_:alignment:)", rank=0.9), content="content")
        self.use_index([old, new, other, unrelated, view, overlay, others])
        # The call leaves out the labels that have a default: every page that has the call's, the
        # deprecated one after the current one
        titles = result_titles(search_apple_docs("onChange(of:)", summary_mode=True))
        self.assertEqual(set(titles[:3]), {"onChange(of:initial:_:)", "onChange(of:value:)", "onChange(of:perform:)"})
        self.assertEqual(titles[2], "onChange(of:perform:)")
        # A member of a type, called the same way
        search = search_apple_docs("View.overlay(content:)", summary_mode=True)
        self.assertEqual(result_titles(search)[0], "overlay(alignment:content:)")

    def test_a_member_typed_after_its_type_goes_before_it(self) -> None:
        view = dict(symbol_doc("documentation/UIKit/uiimageview.md", "UIImageView", "UIKit", kind="class", rank=0.9),
                    content="UIImageView contentMode")
        member = dict(symbol_doc("documentation/UIKit/uiimageview/contentmode.md", "contentMode", "UIKit",
                                 kind="property", rank=0.9, api_name="contentMode"), content="UIImageView contentMode")
        other = dict(symbol_doc("documentation/UIKit/uiimageview/image.md", "image", "UIKit", kind="property",
                                rank=0.9, api_name="image"), content="UIImageView contentMode")
        self.use_index([view, member, other])
        self.assertEqual(result_titles(search_apple_docs("UIImageView contentMode", summary_mode=True))[:2],
                         ["contentMode", "UIImageView"])
        # Only a member the rest of the query names
        self.assertEqual(result_titles(search_apple_docs("UIImageView", summary_mode=True))[0], "UIImageView")

    def test_a_method_typed_with_its_labels_goes_before_its_type(self) -> None:
        for query, file, titles in (
                ("Int64 reportingOverflow(by:) traps", "int64", ["reportingOverflow(by:)"]),
                ("Int64 fit(to:) traps", "int64", ["fit", "fit(to:)"]),
                ("Int64 fit(to: in:) traps", "int64", ["fit(to:)", "fit(to:in:)"]),
                ("Int64 fit(to in) traps", "int64", ["fit(_:)", "fit(to:in:)"]),
                ("Int64 fit(to size: Size, in area: Area) traps", "int64", ["fit(to:)", "fit(to:in:)"]),
                ("Int64 replacing(_:with:) traps", "int64", ["replacing(with:_:)", "replacing(_:with:)"])):
            members = [dict(symbol_doc(f"documentation/Swift/{file}/{number}.md", title, "Swift", "method", 0.9 - number / 100),
                            content=query) for number, title in enumerate(titles)]
            self.use_index([dict(symbol_doc(f"documentation/Swift/{file}.md", "Int64", "Swift", "struct"), content=query),
                            *members])
            self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True))[:2], [titles[-1], "Int64"])

    def test_a_method_typed_with_a_small_label_it_lacks_still_goes_before_its_type(self) -> None:
        query = "UserDefaults string(for:)"
        self.use_index([dict(symbol_doc("documentation/Foundation/userdefaults.md", "UserDefaults", "Foundation"), content=query),
                        dict(symbol_doc("documentation/Foundation/userdefaults/string(forkey).md", "string(forKey:)", "Foundation",
                                        "method", 0.9), content=query)])
        self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True)), ["string(forKey:)", "UserDefaults"])

    def test_empty_brackets_ask_for_a_method_no_less_than_for_a_property(self) -> None:
        self.use_index([dict(symbol_doc(path, title, "Foundation", kind, rank), content="URL path()") for path, title, kind, rank in (
            ("documentation/Foundation/url.md", "URL", "struct", 0.9),
            ("documentation/Foundation/url/path(percentencoded).md", "path(percentEncoded:)", "method", 0.8),
            ("documentation/Foundation/url/path.md", "path", "property", 0.7),
            ("documentation/Foundation/url/parts/path().md", "path()", "method", 0.6))])
        titles = result_titles(search_apple_docs("URL path()", summary_mode=True))
        self.assertEqual(titles[0], "path(percentEncoded:)")

    def test_a_member_typed_in_its_own_case_goes_before_a_nested_type_of_that_name(self) -> None:
        query = "PhotogrammetrySession poses()"
        self.use_index([dict(symbol_doc(f"documentation/RealityKit/photogrammetrysession{page}.md", title, "RealityKit", kind, rank),
                             content=query) for page, title, kind, rank in (
            ("", "PhotogrammetrySession", "class", 0.9), ("/poses", "Poses", "struct", 0.8), ("/request/poses", "poses", "property", 0.7))])
        self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True))[0], "poses")

    def test_a_method_of_a_type_with_a_common_name_stays_before_other_types_of_that_name(self) -> None:
        query = "Image init(systemName:)"
        self.use_index([dict(symbol_doc(path, title, framework, kind, rank), content=query) for path, title, framework, kind, rank in (
            ("documentation/SwiftUI/image/init(systemname).md", "init(systemName:)", "SwiftUI", "initializer", 1.0),
            ("documentation/AppIntents/image.md", "Image", "AppIntents", "struct", 0.9),
            ("documentation/AppIntents/image/init(systemname,istemplate).md", "init(systemName:isTemplate:)", "AppIntents",
             "initializer", 0.8),
            ("documentation/SwiftUI/image.md", "Image", "SwiftUI", "struct", 0.7))])
        self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True))[0], "init(systemName:)")

    def test_a_framework_named_says_which_type_of_that_name_a_call_is_of(self) -> None:
        query = "AppKit NSLayoutManager glyph(at:)"
        self.use_index([dict(symbol_doc(f"documentation/{framework}/nslayoutmanager{page}.md", title, framework, kind, rank),
                             content=query) for framework, page, title, kind, rank in (
            ("UIKit", "", "NSLayoutManager", "class", 0.9), ("AppKit", "", "NSLayoutManager", "class", 0.8),
            ("UIKit", "/glyph(at)", "glyph(at:)", "method", 0.7), ("AppKit", "/glyph(at)", "glyph(at:)", "method", 0.6))])
        result = search_apple_docs(query, summary_mode=True)
        self.assertLess(result.index("`documentation/AppKit/nslayoutmanager/glyph(at).md`"),
                        result.index("`documentation/UIKit/nslayoutmanager/glyph(at).md`"))

    def test_a_method_other_types_inherit_keeps_its_place_before_the_pages_it_ties_with(self) -> None:
        query = "Publisher fail(to:) traps"
        method, other = "documentation/Combine/publisher/fail(to).md", "documentation/Combine/publishers/fail/fail(to).md"
        scene = symbol_doc("documentation/RealityKit/scene/publisher.md", "Publisher", "RealityKit", "struct", 0.1)
        self.use_index([dict(hit, content=query) for hit in (
            symbol_doc(other, "fail(to:)", "Combine", "method", 0.9), symbol_doc(method, "fail(to:)", "Combine", "method", 0.9),
            dict(scene, ancestors=[["Combine/publisher"]]))])
        result = search_apple_docs(query, summary_mode=True)
        self.assertLess(result.index(f"`{method}`"), result.index(f"`{other}`"))

    def test_a_framework_named_among_other_words_has_a_page_in_the_first_three(self) -> None:
        query = "CarPlay audio entitlement requirements"
        notes = [dict(symbol_doc(f"documentation/Notes/{number}.md", f"Release {number}", "Notes", "article", 0.9), content=query)
                 for number in range(4)]
        page = dict(symbol_doc("documentation/CarPlay/audio.md", "Audio apps", "CarPlay", "article", 0.7), content=query)
        self.use_index([*notes, page])
        self.assertEqual(result_titles(search_apple_docs(query, summary_mode=True)),
                         ["Release 0", "Release 1", "Audio apps", "Release 2", "Release 3"])
        named = dict(symbol_doc("documentation/Notes/carplay.md", "CarPlay", "Notes", "class", 0.1), content=query)
        self.use_index([*notes, page, named])
        titles = result_titles(search_apple_docs(query, summary_mode=True))
        self.assertLess(titles.index("Release 3"), titles.index("Audio apps"))

    def test_a_symbol_the_framework_lacks_is_named_where_it_is(self) -> None:
        path = "documentation/XCUIAutomation/xcuielement/waitforexistence(timeout).md"
        other = dict(symbol_doc("documentation/XCTest/wait.md", "wait(for:)", "XCTest", "method"), content="waitForExistence")
        self.use_index([other, symbol_doc(path, "waitForExistence(timeout:)", "XCUIAutomation", "method")])
        note = f"XCTest has no page named 'waitForExistence', XCUIAutomation has (-> expand_result: {path})"
        for query in ("waitForExistence", "waitForExistence(timeout:)"):
            self.assertIn(note, search_apple_docs(query, framework="XCTest"))
            self.assertIn(note, expand_result(query, framework="XCTest"))
        self.assertNotIn("has no page", search_apple_docs("waitForExistence", framework="XCUIAutomation"))

    def test_no_framework_is_said_to_lack_a_symbol_it_has(self) -> None:
        self.use_index([symbol_doc("documentation/AppKit/textcontainer.md", "TextContainer", "AppKit", "class", platforms=["macos"]),
                        symbol_doc("documentation/UIKit/textcontainer.md", "TextContainer", "UIKit", "class", platforms=["ios"]),
                        symbol_doc("documentation/Dispatch/queue/main.md", "main", "Dispatch", "property")])
        self.assertNotIn("has no page", search_apple_docs("TextContainer", framework="UIKit", platform="macos"))
        self.assertNotIn("'main'", expand_result("TextContainer.main", framework="UIKit"))

    def test_a_macro_the_framework_lacks_is_named_where_it_is(self) -> None:
        self.use_index([symbol_doc("documentation/SwiftUI/view.md", "View", "SwiftUI", "protocol"),
                        symbol_doc("documentation/SwiftData/delete/model.md", "Model", "SwiftData", "associatedtype"),
                        symbol_doc("documentation/SwiftData/model().md", "Model()", "SwiftData", "macro")])
        self.assertIn("SwiftData has (-> expand_result: documentation/SwiftData/model().md)",
                      expand_result("@Model", framework="SwiftUI"))

    def test_a_member_a_type_inherits_goes_before_it(self) -> None:
        image = dict(symbol_doc("documentation/UIKit/uiimageview.md", "UIImageView"),
                     content="UIImageView contentMode", ancestors=[["UIKit/uiview"]])
        prop = symbol_doc("documentation/UIKit/uiview/contentmode-swift.property.md", "contentMode", kind="property")
        enum = symbol_doc("documentation/UIKit/uiview/contentmode-swift.enum.md", "ContentMode", kind="enum")
        button = dict(symbol_doc("documentation/UIKit/uibutton.md", "UIButton"), ancestors=[["UIKit/uiview"]])
        own = symbol_doc("documentation/UIKit/uibutton/frame.md", "frame", kind="property")
        inherited = symbol_doc("documentation/UIKit/uiview/frame.md", "frame", kind="property")
        label = dict(symbol_doc("documentation/UIKit/uilabel.md", "UILabel"), content="UILabel backgroundColor")
        color = symbol_doc("documentation/UIKit/uiview/backgroundcolor.md", "backgroundColor", kind="property")
        index = self.use_index([image, enum, prop, button, inherited, own, label, color])
        result = search_apple_docs("UIImageView contentMode", summary_mode=True)
        self.assertEqual(result_titles(result)[:3], ["contentMode", "UIImageView", "ContentMode"])
        self.assertIn("file_path STARTS WITH", json.dumps(index.multi_searches))
        index.documents.extend(dict(symbol_doc(f"documentation/Kit/{i}.md", f"Article {i}", kind="article", rank=0.1),
                                    content="UIButton frame") for i in range(apple_docs_mcp.SYMBOL_CANDIDATES))
        result = search_apple_docs("UIButton frame", summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["frame", "UIButton"])
        self.assertIn(own["file_path"], result)
        self.assertNotIn(inherited["file_path"], result)
        index.searches.clear()
        self.assertEqual(result_titles(search_apple_docs("UILabel backgroundColor", summary_mode=True)),
                         ["UILabel", "backgroundColor"])
        self.assertEqual([path for search in index.searches
                          for path in re.findall(r'file_path STARTS WITH "([^"]+)"', search.get("filter", ""))],
                         ["documentation/UIKit/uilabel/"])

    def test_an_inherited_member_goes_right_behind_its_type(self) -> None:
        nested = dict(symbol_doc("documentation/Kit/output/droppedframereplacementpolicy.md",
                                 "DroppedFrameReplacementPolicy", "Kit", kind="enum"),
                      content="DroppedFrameReplacementPolicy hashValue example", ancestors=[["Swift/hashable"]])
        value = symbol_doc("documentation/Swift/hashable/hashvalue.md", "hashValue", "Swift", kind="property")
        view = dict(symbol_doc("documentation/MapKit/mkmapview.md", "MKMapView", "MapKit"),
                    content="MKMapView frame", ancestors=[["AppKit/nsview", "UIKit/uiview"]])
        mac = dict(symbol_doc("documentation/AppKit/nsview/frame.md", "frame", "AppKit", kind="property",
                              platforms=["macOS"]), imp=1012)
        ios = dict(symbol_doc("documentation/UIKit/uiview/frame.md", "frame", kind="property",
                              platforms=["iOS"]), imp=5016)
        self.use_index([nested, value, view, mac, ios])
        result = search_apple_docs("DroppedFrameReplacementPolicy hashValue example", summary_mode=True)
        self.assertEqual(result_titles(result)[:2], ["DroppedFrameReplacementPolicy", "hashValue"])
        for platform, wanted, other in (("", ios, mac), ("macos", mac, ios)):
            result = search_apple_docs("MKMapView frame", platform=platform, summary_mode=True)
            self.assertEqual(result_titles(result)[:2], ["frame", "MKMapView"])
            self.assertIn(wanted["file_path"], result)
            self.assertNotIn(other["file_path"], result)

    def test_a_call_or_dotted_name_finds_an_inherited_member(self) -> None:
        label = dict(symbol_doc("documentation/UIKit/uilabel.md", "UILabel"), ancestors=[["UIKit/uiview"]])
        init = symbol_doc("documentation/UIKit/uiview/init(frame).md", "init(frame:)", kind="init")
        image = dict(symbol_doc("documentation/UIKit/uiimageview.md", "UIImageView"),
                     content="UIImageView.contentMode", ancestors=[["UIKit/uiview"]])
        prop = symbol_doc("documentation/UIKit/uiview/contentmode.md", "contentMode", kind="property")
        method = symbol_doc("documentation/UIKit/uiview/layoutifneeded.md", "layoutIfNeeded()", kind="method")
        index = self.use_index([label, init, image, prop, method])
        self.assertEqual(result_titles(search_apple_docs("UILabel(frame:)"))[:1], ["init(frame:)"])
        self.assertEqual(result_titles(search_apple_docs("UIImageView.layoutIfNeeded()"))[:1], ["layoutIfNeeded()"])
        self.assertEqual(len([s for s in index.searches if "file_path STARTS WITH" in s.get("filter", "")]), 2)
        self.assertEqual(result_titles(search_apple_docs("UIImageView.contentMode"))[:1], ["contentMode"])
        self.assertTrue(expand_result("UIImageView.contentMode").startswith("# contentMode\n"))


class TestLinkedPages(ToolTestCase):
    """A framework named also brings the pages of the name it links to in other frameworks."""

    FRAMEWORKS = ["SwiftData", "Foundation", "OtherKit", "HIG"]

    def docs(self) -> List[Dict[str, Any]]:
        stubs = [symbol_doc(f"documentation/{name}/{name.lower()}.md", name, name, kind="module") for name in self.FRAMEWORKS]
        article = dict(symbol_doc("documentation/SwiftData/filtering.md", "Filtering data", "SwiftData", kind="article",
                                  rank=0.9), content="SwiftData #Predicate")
        linked = dict(symbol_doc("documentation/Foundation/predicate(_).md", "Predicate()", "Foundation", kind="macro",
                                 rank=0.1, api_name="Predicate"), linked_by=["SwiftData"])
        unlinked = symbol_doc("documentation/OtherKit/predicate(_).md", "Predicate()", "OtherKit", kind="macro",
                              rank=0.1, api_name="Predicate")
        button = dict(symbol_doc("documentation/Foundation/button.md", "Button", "Foundation", kind="struct", rank=0.1),
                      linked_by=["HIG"])
        buttons = dict(symbol_doc("documentation/HIG/buttons.md", "Buttons", "HIG", kind="article", rank=0.1),
                       content="HIG Button")
        fields = dict(symbol_doc("documentation/HIG/text-fields.md", "Text fields", "HIG", kind="article", rank=0.1),
                      content="HIG TextField")
        text_field = symbol_doc("documentation/SwiftUI/textfield.md", "TextField", "SwiftUI", kind="struct", rank=0.1)
        return stubs + [article, linked, unlinked, button, buttons, fields, text_field]

    def test_the_pages_a_named_framework_links_to_join(self) -> None:
        index = self.use_index(self.docs())
        result = search_apple_docs("SwiftData #Predicate", summary_mode=True)
        # The linked page, not the other framework's page of that name
        self.assertEqual(re.findall(r"^Path: `([^`]+)`$", result, re.MULTILINE)[0],
                         "documentation/Foundation/predicate(_).md")
        self.assertNotIn("OtherKit", result)
        # Not when a framework named has a page titled with the name ('Buttons' is HIG's page for Button)
        result = search_apple_docs("HIG Button", summary_mode=True)
        self.assertEqual(result_titles(result)[0], "Buttons")
        self.assertNotIn("Foundation", result)
        # The same for a type typed inside the query (N1): 'Text fields' is HIG's TextField
        self.assertEqual(result_titles(search_apple_docs("HIG TextField", summary_mode=True)), ["Text fields"])

    def test_an_index_without_the_field_serves_as_before(self) -> None:
        index = self.use_index(self.docs())
        patcher = patch.object(apple_docs_mcp, "filterable_attributes",
                               lambda: [name for name in FILTERABLE if name != "linked_by"])
        patcher.start()
        self.addCleanup(patcher.stop)
        result = search_apple_docs("SwiftData #Predicate", summary_mode=True)
        self.assertNotIn("Foundation", result)
        self.assertEqual(result_titles(result), ["Filtering data"])
        # No search was sent on the field, and none to find out
        self.assertEqual([s for s in index.searches if "linked_by" in s.get("filter", "")], [])


class TestCutText(unittest.TestCase):
    """cut_text closes a code block its cut leaves open."""

    def test_closes_an_open_code_block(self) -> None:
        self.assertEqual(cut_text("intro\n```swift\nlet x = 1\nlet y = 2\n", 25), "intro\n```swift\nlet x = 1\n```")

    def test_keeps_a_closed_code_block(self) -> None:
        self.assertEqual(cut_text("```\nx\n```\nmore text", 9), "```\nx\n```")

    def test_nothing_left(self) -> None:
        self.assertEqual(cut_text("text", -5), "")


if __name__ == "__main__":
    unittest.main()
