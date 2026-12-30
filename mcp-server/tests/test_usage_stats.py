import json
import os
import tempfile
import unittest
from base64 import b64encode
from datetime import datetime
from pathlib import Path
from typing import Any
from unittest.mock import patch
from zoneinfo import ZoneInfo

from starlette.testclient import TestClient

import apple_docs_mcp
import log_reader
import usage_stats
from tests.test_mcp_server_unit import MCP_HEADERS, ToolTestCase, mcp_message, symbol_doc

PASSWORD = "a long test password"
HOME = "203.0.113.50"
OFFICE = "2001:db8:aa:bb::7"
CLAUDE_AI = "160.79.104.9"
TAB_PAGES = [symbol_doc(f"documentation/UIKit/tabbar{number}.md", f"Tab bar {number}", rank=1 - number / 100)
             for number in range(1, 8)]


class UsageTestCase(ToolTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.now = datetime(2026, 12, 15, 12, tzinfo=ZoneInfo("America/New_York")).timestamp()
        self.enterContext(patch.object(usage_stats.usage, "clock", lambda: self.now))
        self.addCleanup(usage_stats.usage._reset)
        self.use_index([*TAB_PAGES, symbol_doc("documentation/SwiftUI/button.md", "Button", "SwiftUI")])

    def serve(self, password: str = PASSWORD) -> Any:
        with (patch.object(apple_docs_mcp, "DASHBOARD_PASSWORD", password),
              patch.object(apple_docs_mcp, "LOG_PATH", str(self.folder))):
            app = apple_docs_mcp.create_app()
        return TestClient(app, base_url="http://xdocs.dev", client=("172.18.0.2", 50000))

    def call(self, client: Any, tool: str, address: str = HOME, agent: str = "claude-code/2.4.12 (cli)", **arguments: Any) -> str:
        self.now += 5
        reply = client.post("/mcp", headers={
            **MCP_HEADERS, "MCP-Protocol-Version": "2025-06-18", "X-Forwarded-For": address, "User-Agent": agent,
        }, json={"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}})
        return str(mcp_message(reply)["result"]["content"][0]["text"])

    def search(self, client: Any, query: str, address: str = HOME, **more: Any) -> str:
        return self.call(client, "search_apple_docs", address, query=query, summary_mode=True, **more)

    def data(self, client: Any, range: str = "today", settled: bool = True) -> dict[str, Any]:
        self.now += 600 if settled else 0
        reply = client.get(f"/mcp/stats/data?range={range}", auth=("admin", PASSWORD))
        self.assertEqual(reply.status_code, 200, reply.text)
        return dict(reply.json())

    def saved(self) -> bytes:
        return b"".join(path.read_bytes() for path in self.folder.rglob("*") if path.is_file())


class TestAccess(UsageTestCase):
    def test_without_a_password_set_there_is_no_page_and_nothing_is_kept(self) -> None:
        for password in ("", "  "):
            with self.serve(password) as client:
                self.search(client, "nothing has this name")
                for path in ("/mcp/stats", "/mcp/stats/data", "/mcp/stats/logs"):
                    self.assertEqual(client.get(path, auth=("admin", password)).status_code, 404)
        self.assertEqual(self.saved(), b"")

    def test_only_the_password_opens_the_page_and_no_other_site_can_read_it(self) -> None:
        with self.serve() as client:
            for path in ("/mcp/stats", "/mcp/stats/data", "/mcp/stats/logs"):
                for auth in (None, ("admin", "wrong"), ("root", PASSWORD), ("admin", "")):
                    refused = client.get(path, auth=auth)
                    self.assertEqual(refused.status_code, 401)
                    self.assertNotIn("calls", refused.text)
                opened = client.get(path, auth=("admin", PASSWORD), headers={"Origin": "https://evil.example"})
                self.assertEqual(opened.status_code, 200)
                self.assertEqual(opened.headers["cache-control"], "no-store")
                self.assertIn("noindex", opened.headers["x-robots-tag"])
                self.assertIn("default-src 'none'", opened.headers["content-security-policy"])
                self.assertNotIn("access-control-allow-origin", opened.headers)

    def test_guessing_the_password_locks_the_address_out(self) -> None:
        with self.serve() as client:
            def status(password: str, address: str) -> int:
                return int(client.get("/mcp/stats", auth=("admin", password), headers={"X-Forwarded-For": address}).status_code)

            self.assertEqual({status(f"guess {number}", OFFICE) for number in range(10)}, {401})
            self.assertEqual(status(PASSWORD, OFFICE), 429)
            self.assertEqual(status(PASSWORD, "2001:db8:aa:bb::8"), 429)
            self.assertEqual(status(PASSWORD, HOME), 200)
            self.now += usage_stats.LOCK_SECONDS
            self.assertEqual(status(PASSWORD, OFFICE), 200)


class TestLogs(UsageTestCase):
    def read(self, client: Any, **asked: Any) -> Any:
        return client.get("/mcp/stats/logs", params=asked, auth=("admin", PASSWORD))

    def test_the_newest_lines_come_with_those_around_them_across_rotated_files(self) -> None:
        (self.folder / "mcp-server.log.2").write_text("one\nERROR two\nthree\n")
        (self.folder / "mcp-server.log.1").write_text("four\nfive é\n\nsix\n")
        (self.folder / "mcp-server.log").write_text("seven\nerror eight\nnine\nten")
        with self.serve() as client, patch.object(log_reader, "BLOCK", 5):
            self.assertEqual(self.read(client, lines=5).json(),
                             {"log": "server", "more": True, "lines": ["six", "seven", "error eight", "nine", "ten"]})
            self.assertEqual(self.read(client, match="Error", around=1).json()["lines"],
                             ["one", "ERROR two", "three", "seven", "error eight", "nine"])
            self.assertEqual(self.read(client, match=["four", "é"]).json()["lines"], ["four", "five é"])
            self.assertEqual(self.read(client, log="indexer").json(), {"log": "indexer", "more": False, "lines": []})

    def test_no_address_or_secret_is_shown_or_can_be_searched_for(self) -> None:
        signed_in = b64encode(f"admin:{PASSWORD}".encode()).decode()
        hidden = [HOME, OFFICE, "::ffff:203.0.113.9", "a-master-key", PASSWORD, signed_in]
        (self.folder / "mcp-server.log").write_text("".join(f"2026-12-15 12:00:00,123 line {text}:443 end\n" for text in hidden)
                                                    + f"[{OFFICE}] ('{HOME}', 51) {HOME}. {HOME}/32 \x1b[2m=\x1b[0m{HOME}\n")
        with patch.dict(os.environ, {"MEILI_MASTER_KEY": "a-master-key"}), self.serve() as client:
            shown = self.read(client).json()["lines"]
            self.assertEqual(len(shown), len(hidden) + 1)
            for text in (*hidden, "203.0", "db8"):
                self.assertNotIn(text, "\n".join(shown))
                self.assertEqual(self.read(client, match=text).json()["lines"], [])
            self.assertTrue(shown[0].startswith("2026-12-15 12:00:00,123 line [address]"))

    def test_only_lines_since_the_running_version_was_deployed_are_shown(self) -> None:
        log = self.folder / "mcp-server.log"
        log.write_text("ERROR fixed\nold end")
        first, second = (datetime(2026, 12, day, 12, tzinfo=ZoneInfo("America/New_York")) for day in (15, 16))
        log_reader.mark_release(self.folder, "9.1.0", first)
        log_reader.mark_release(self.folder, "9.1.0", second)
        marked = "=== New version 9.1.0, 2026-12-15 12:00:00 EST ==="
        with self.serve() as client:
            self.assertEqual(self.read(client, match="error", around=1).json()["lines"], [marked])
            with log.open("a") as file:
                file.write("new start\nERROR open\n=== New version 9.2.0, 2026-12-15 13:00:00 EST ===\n")
            self.assertEqual(self.read(client, match="error", around=1).json()["lines"],
                             [marked, "new start", "ERROR open", "=== New version 9.2.0, 2026-12-15 13:00:00 EST ==="])
            self.assertEqual(self.read(client, match="error", older=1).json()["lines"], ["ERROR fixed", marked, "ERROR open"])
            self.assertEqual(self.read(client, log="supervisor").json()["lines"], [marked])

    def test_only_the_named_logs_can_be_read(self) -> None:
        with self.serve() as client:
            for log in ("usage.db", "../usage", "mcp-server.log", "/etc/passwd", ""):
                self.assertEqual(self.read(client, log=log).status_code, 400)
            self.assertEqual(self.read(client, lines="many").status_code, 400)


class TestCounting(UsageTestCase):
    def test_problems_reach_the_page_with_the_call_to_run_again(self) -> None:
        with self.serve() as client:
            self.search(client, "xyzzy kit", framework="UIKit")
            listed = self.search(client, "Tab bar")
            fifth = next(line for line in listed.split("\n## 5. ")[1].splitlines() if line.startswith("Path: ")).split("`")[1]
            self.call(client, "expand_result", file_path=fifth)
            self.search(client, "Tab", OFFICE)
            self.search(client, "Tab bar 5", OFFICE)
            self.search(client, "Button", OFFICE)
            self.assertIn("## 1. Button ", self.search(client, "Button style", OFFICE))
            self.call(client, "expand_result", file_path="NoSuchView")
            self.call(client, "search_apple_docs", query="Button", platforms="secret value")
            self.search(client, "Tab bar", CLAUDE_AI)
            self.search(client, "Tab bar 1", CLAUDE_AI)
            data = self.data(client)

        lists = {kind: [(row["args"], list(row["details"]), list(row["apps"])) for row in found["rows"]]
                 for kind, found in data["lists"].items()}
        self.assertIn(({"query": "xyzzy kit", "framework": "UIKit"}, [""], ["claude-code"]), lists["nothing"])
        self.assertIn(({"query": "Tab bar"}, [f"low\t5\t{fifth}"], ["claude-code"]), lists["wrong"])
        self.assertIn(({"query": "Tab"}, ['again\t{"query": "Tab bar 5"}'], ["claude-code"]), lists["wrong"])
        self.assertIn(({"query": "Button"}, [""], ["claude-code"]), lists["unknown"])
        self.assertEqual(lists["missing"], [({"file_path": "NoSuchView"}, [""], ["claude-code"])])
        self.assertEqual(len(lists["wrong"]), 2)
        counts = data["current"]
        self.assertEqual(counts["invalid"], {"search_apple_docs\tplatforms\tnot an argument": 1})
        self.assertEqual((counts["search"]["hosted"], counts["hosted"][""], counts["caller"][""]), (2, 2, 2))
        self.assertEqual(counts["app"], {"claude-code\t2.4.12": 11})

    def test_every_search_is_kept_and_nothing_on_disk_says_who_called(self) -> None:
        with self.serve() as client:
            for address in (HOME, OFFICE):
                self.search(client, "Button", address)
                self.search(client, "mail jane.doe@example.com about token=Zx81kdP29xQpLm xyzzy", address)
            for number in (2, 3):
                self.assertIn("Search Results", self.search(client, f"{number}"))
            client.get("/mcp/stats", auth=("admin", "wrong"), headers={"X-Forwarded-For": HOME})
            lists = self.data(client)["lists"]
        self.assertEqual({row["args"]["query"]: row["callers"] for row in lists["unknown"]["rows"]}, {"Button": 2, "2": 1, "3": 1})
        saved = self.saved()
        self.assertIn(b"mail [email] about token=[removed] xyzzy", saved)
        for secret in (b"jane.doe", b"Zx81kdP29xQpLm", b"203.0.113", b"2001:db8", PASSWORD.encode(), b"wrong"):
            self.assertNotIn(secret, saved)

    def test_yesterday_shows_that_day_alone_with_the_hour_of_each_problem(self) -> None:
        with self.serve() as client:
            self.search(client, "xyzzy kit")
            self.assertEqual(self.data(client, "yesterday")["current"], {"speed": {}})
            self.now += 86400
            self.search(client, "Button")
            data = self.data(client, "yesterday")
        self.assertEqual((data["first"], data["last"]), ("2026-12-15", "2026-12-15"))
        self.assertEqual(data["current"]["call"], {"search_apple_docs\tnothing": 1})
        self.assertEqual(data["hourly"], [["2026-12-15", 12, 1]])
        self.assertEqual(data["moments"], [["nothing", "2026-12-15", 12, 1]])

    def test_a_word_is_shown_once_ten_callers_used_it_that_day(self) -> None:
        with self.serve() as client:
            for number in range(8):
                self.search(client, "Button", f"198.51.100.{number}")
            for number in range(5):
                self.search(client, "Button", f"160.79.104.{number}")
            self.assertNotIn("word", self.data(client)["current"])
            self.search(client, "Button", "198.51.100.99")
            self.assertEqual(self.data(client)["current"]["word"], {"button": 14})

    def test_a_flood_of_made_up_names_hides_no_real_app_or_caller(self) -> None:
        self.enterContext(patch.object(usage_stats, "MAX_KEYS", 3))
        self.enterContext(patch.object(usage_stats, "MAX_CALLERS", 3))
        with self.serve() as client:
            for number in range(6):
                self.search(client, f"xyzzy kit {number}", agent=f"made-up-{number}/1.0")
            self.search(client, "Button", OFFICE)
            counts = self.data(client)["current"]
        self.assertEqual(counts["app"]["claude-code\tother"], 1)
        self.assertEqual(sum(counts["app"].values()), 7)
        self.assertEqual(counts["caller"][""], 2)

    def test_a_failure_in_counting_never_reaches_a_caller(self) -> None:
        with self.serve() as client:
            with patch.object(usage_stats, "Call", side_effect=RuntimeError("counting broke")):
                self.assertIn("Search Results", self.search(client, "Button"))
            with patch.object(usage_stats.Usage, "_take_call", side_effect=RuntimeError("counting broke")):
                self.assertIn("Search Results", self.search(client, "Button"))
                self.assertEqual(self.data(client)["current"]["lost"], {"RuntimeError": 1})
            with patch.object(usage_stats.Usage, "_write", side_effect=OSError("disk full")):
                self.assertIn("Search Results", self.search(client, "Button"))
                self.assertEqual(self.data(client)["trouble"], "OSError")
            self.assertEqual(self.data(client)["current"]["call"], {"search_apple_docs\tok": 1})


class TestKeeping(UsageTestCase):
    def test_counts_survive_a_restart(self) -> None:
        for _ in range(2):
            with self.serve() as client:
                self.search(client, "Button")
                self.search(client, "xyzzy kit")
        with self.serve() as client:
            data = self.data(client)
        self.assertEqual(data["current"]["call"], {"search_apple_docs\tok": 2, "search_apple_docs\tnothing": 2})
        self.assertEqual(data["current"]["search"], {"none": 2, "nothing": 2})
        self.assertEqual(data["lists"]["nothing"]["rows"][0]["times"], 2)
        self.assertEqual(len(data["starts"]), 3)

    def test_a_kept_search_says_which_version_answered_it(self) -> None:
        for version in ("9.0.0", "9.1.0"):
            with patch.object(apple_docs_mcp, "SERVER_VERSION", version), self.serve() as client:
                self.search(client, "xyzzy kit")
        with patch.object(apple_docs_mcp, "SERVER_VERSION", "9.1.0"), self.serve() as client:
            nothing = self.data(client)["lists"]["nothing"]
            self.assertEqual(client.get("/mcp/stats/export").status_code, 401)
            export = client.get("/mcp/stats/export", auth=("admin", PASSWORD)).json()
            later = client.get("/mcp/stats/export?since=2026-12-16", auth=("admin", PASSWORD)).json()
        self.assertEqual(([row["version"] for row in nothing["rows"]], nothing["now"]), (["9.1.0", "9.0.0"], 1))
        self.assertEqual([row[:5] for row in export["texts"]], [
            ["2026-12-15", version, "nothing", "search_apple_docs", '{"query": "xyzzy kit"}'] for version in ("9.0.0", "9.1.0")])
        self.assertEqual(len(export["starts"]), 3)
        self.assertEqual((later["texts"], later["counts"], later["starts"]), ([], [], []))

    def test_an_export_still_downloading_does_not_stop_a_save(self) -> None:
        self.enterContext(patch.object(usage_stats, "EXPORT_ROWS", 1))
        with self.serve() as client:
            for query in ("xyzzy kit", "plugh kit", "frobnicate kit"):
                self.search(client, query)
            self.now += 600
            download = usage_stats.usage.export("")
            start = next(download)
            self.search(client, "later kit")
            self.now += 600
            self.assertEqual(self.data(client)["trouble"], "")
            self.assertIn(b"later kit", self.saved())
        self.assertEqual(len(json.loads(start + "".join(download))["texts"]), 3)

    def test_everything_is_kept_for_190_days(self) -> None:
        day = 86400
        with self.serve() as client:
            self.search(client, "xyzzy kit")
            self.now += 189 * day
            self.data(client)
            self.assertEqual(client.get("/mcp/stats/export", auth=("admin", PASSWORD)).json()["texts"][0][4], '{"query": "xyzzy kit"}')
            self.now += day
            self.data(client)
            self.assertNotIn(b"xyzzy", self.saved())
            self.assertNotIn(b"nothing", self.saved())


if __name__ == "__main__":
    unittest.main()
