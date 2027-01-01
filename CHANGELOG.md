# Changelog

Release notes for the xdocs MCP server (`mcp-server/`), its indexer and its deployment, newest first. Versions are `SERVER_VERSION` in `mcp-server/apple_docs_mcp.py`; most releases are also a commit titled `MCP server <version>: …` (`git log --grep '^MCP server'`). The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [3.10.4] - 2027-01-01

### Search
- A method typed with its type comes first: `MLModel prediction(from:options:)`, also with words around it or pasted as declared.
- Release notes: "iOS 26.2 release notes" returns that exact page first. Platform names and version numbers now count in article titles.
- A search limited to the wrong framework says which one has the symbol (`performAccessibilityAudit` is in XCUIAutomation, not XCTest). `expand_result` does too.
- A framework named in a query ("CarPlay") usually gets a page in the first three results.
- An inherited method's page no longer drops below pages it ties with.

### Eval (3.10.3 → 3.10.4)
- 1,027 real searches: top three changed in 50. One is worse: "Xcode 27.4 release notes", a page Apple hasn't published.
- 4,200 method searches: right page first in 3,031, from 2,089.
- 894 release-note searches: right page first in 604, from 442.
- Query sets: hit@3 higher in four, the same in three. Three queries are one place lower.
- Tried and dropped: boosting every page of the framework named, lowering pages whose matched words are far apart, counting a version for less than a word.

## [3.10.3] - 2026-12-31

- Server instructions are shorter and say only what is searched.
- Instructions and tool descriptions no longer show line breaks in mid-sentence.

## [3.10.2] - 2026-12-30

### Search
- A word the docs don't have no longer empties the search: it is left out, and the reply names it.
- A name no page has is searched by its beginning, then by its words.
- Every symbol a query names is found, at most three pages a name.
- Members of a type come right after it ("UIApplication.State inactive").
- An article whose whole title is in the query ranks as a named page.
- A function typed in its own case goes before a type spelled the same (`scrollEdgeEffectStyle`).
- An unknown `framework` shows results from all of them, with suggested names.
- When nothing reaches `relevance_threshold`, the reply lists the three closest pages.
- `expand_result` opens paths as Apple writes them: no `.md`, with colons, or a whole URL.

### Usage page
- A repeat search no longer counts against the first when that one already had the answer.
- `/mcp/stats/logs` shows only the running version's lines; `older=1` adds the rest.
- Colour codes are taken out of Meilisearch's log.

### Eval (3.10.1 → 3.10.2)
- 483 real searches: 1 finds nothing, from 12. Same speed.
- Gut checks hit@3 0.821 → 0.823, other sets unchanged.

## [3.10.1] - 2026-12-30

- `GET /mcp/stats/logs` returns the server's logs, behind the usage page's password, with addresses and secrets blanked out.
- Failed searches are logged without emails, links or keys.
- Supervisor's log survives a deploy.

## [3.10.0] - 2026-12-29

### Search
- "How do I present a sheet in SwiftUI?" finds SwiftUI's own page first (was fifth).
- Plurals find the thing itself within a framework: "SwiftUI sheets", "UIKit storyboards".
- "iPhone" and "iPad" are searched as words, not as enum cases of that name.
- `expand_result` opens calls: `View.onChange(of:)`, `UIImage(systemName:)`.

### Usage page
- New private page at `/mcp/stats`: failed searches first, then usage. Needs `DASHBOARD_PASSWORD`; without it there is no page and nothing is counted.
- Counts and search texts are kept for 190 days. No address is stored.
- Privacy policy updated, effective December 29, 2026.

### Eval (3.9.0 → 3.10.0)
- hit@3: golden 0.912 → 0.926, gut checks 0.810 → 0.821, holdout 0.760 → 0.800, how-to 0.609 → 0.625, framework topics 0.533 → 0.850.
- Still weak: "request camera permission", "read heart rate from HealthKit".

## [3.9.0] - 2026-12-13

- A type with a member it inherits finds the member: "UIImageView contentMode", `UILabel(frame:)`. `expand_result` does too.
- New index field `ancestors`; one rebuild (`PROCESSOR_VERSION` 7).
- Eval: 92 such queries, hit@3 0.293 → 0.957. Other sets unchanged but for one gut check.

## [3.8.0] - 2026-12-12

### Search
- A query naming a framework also returns its main page.
- Calls and pasted declarations find their symbol: `UIImage(systemName:)`, `init(from decoder: Decoder)`.
- `@`, `#`, `#selector(...)` and punctuation around names are handled; "vs" is ignored.
- Spoken names work: "table view delegate", "document picker", "persistent container".
- Entitlement and Info.plist keys find their page.
- A symbol named in a longer query is looked up by name.
- "SwiftData #Predicate" finds the page in Foundation that SwiftData's docs link to.
- Deprecated pages rank lower unless named.
- Ties go to the page most linked to.
- Copies of inherited symbols in packages are hidden when the original is listed.
- About a third faster: 25 → 17 ms median.

### Tools
- Results show availability, judged for the `platform` asked.
- Long pages are shown from the section that matches best.
- `list_frameworks` and `get_version` count pages.

### Indexer
- New fields `imp`, `linked_by`, `inherited` and `availability`; one rebuild (`PROCESSOR_VERSION` 6).
- Platforms are no longer guessed from a page's text.
- Pages with a deprecated Swift or DriverKit entry are flagged.
- `is_framework_main` removed.

### Fixes
- Every tool resolves framework names the same way ("Core Location", CareKit, App Store).
- `platform` keeps pages that list no platforms.
- `init?(` and `init!(` are not wildcards.
- `expand_result` reads headings with `_` or a double space.
- A failed rebuild no longer changes the live index's settings.
- `/health` says `unhealthy` when Meilisearch stops answering.
- An empty `MEILI_SEARCH_KEY` falls back to the master key.
- Port 8001 is published on `127.0.0.1` only.

### Eval (3.7.0 → 3.8.0)
- hit@3: golden 0.912 → 0.912, dev 0.763 → 0.856, holdout 0.720 → 0.760, gut checks 0.751 → 0.812.
- New `mcp-server/tests/gut_check_queries.json`: 469 realistic queries (168 from the search research, 107 written blind, 194 from two Claude sessions building iOS apps).

## [3.7.0] - 2026-12-10

- Meilisearch 1.60 (was 1.49). The deploy backs up the database, then upgrades it in place.
- A rebuild took about 20% longer than on 1.49, measured locally.
- A deploy fails if the new container doesn't serve.

## [3.6.0] - 2026-12-10

- The official MCP SDK replaces fastmcp; protocol 2026-07-28 is supported.
- Web clients from any site can connect (CORS).
- Python 3.14.
- Rate limit 120 POSTs a minute per address (was 60). `GET /mcp` and OAuth probes no longer count.
- Why 120: at 60, 27 addresses were refused in 2026-11/12, most only a little over the limit. The top 10 had 89% of refusals, 83% were `POST /mcp`, and no platform address was refused.

## [3.5.3] - 2026-11-18

- Privacy policy, and a separate rate limit for Claude's and ChatGPT's addresses.

## [3.5.2] - 2026-10-28

- `expand_result` reads only the current DocC layout, which every page now has.

## [3.5.1] - 2026-10-27

- "Metal device" finds `MTLDevice`, "AppKit color" `NSColor`, "Contacts store" `CNContactStore`.
- The results note names the types that matched in their own spelling.

## [3.5.0] - 2026-10-26

- `@State`, `@Model` and `#Preview` find their page.
- `Product.purchase` finds the member.
- "UIKit Button" finds `UIButton`.
- Naming a framework no longer hides pages that don't repeat its name.
- Titles holding the query's words rank a little higher.
- Deprecated pages sort after the pages they tie with.
- Long pages point at the part that matches.
- Links to a preferred overload open its group page.
- `expand_result` reads the new heading layout.
- The indexer rebuilds when the live index lacks a field (indexer version 5).

## [3.4.3] - 2026-10-26

- Links in results are valid markdown and never cut in half.
- A page without a heading gets a title.
- Clearer replies for an unknown framework, platform or section.
- The index keeps every framework value (indexer version 4, one rebuild).

## [3.4.2] - 2026-10-26

- `/health` is healthy from 363,000 documents.

## [3.4.1] - 2026-10-26

- Equally relevant pages go shallower path first, then shorter.

## [3.4.0] - 2026-10-20

- Deprecated pages are marked, with what to use instead. One found only by that note ranks lower (`PROCESSOR_VERSION` 3, one rebuild).
- Search hints drop the `./` and `../` of links.

## [3.3.0] - 2026-10-20

- Local links become `expand_result` paths.
- Sections keep their subsections.
- Spaced names find the type or framework they spell.
- Replies stay within `token_budget`.

## [3.2.0] - 2026-10-19

- Rebuilds no longer interrupt search: the new index is swapped in.
- The indexer checks every Meilisearch task, the disk space and that the image is complete.
- Whole pages in `expand_result`, in parts.
- Wildcard listing and better ranking.
- Chunks and metadata fixed.
- `landing/SKILL.md` is the only copy of the skill.

## [3.1.0] - 2026-10-02

- `expand_result` takes a `framework` for ambiguous symbols and names the other matches.
- `strict_framework`, which did nothing, is deprecated.

## [3.0.2] - 2026-10-02

- Replies stay within `token_budget`.
- Code blocks cut short are closed.
- Wildcard examples that work.

## [3.0.1] - 2026-10-02

- Questions with `?` are searched as text.
- Exact paging within the token budget, and correct totals.
- `expand_result` finds lowercase and exact-case symbols.
- `serverInfo` carries the version.

## [3.0.0] - 2026-10-01

- Slow wildcard patterns can no longer hang the server.
- Inputs are capped.
- `choose_framework` and `current_framework` removed.
- Paths for `expand_result` are never cut.
- Errors are returned as `ToolError`, results as text only.
- No periodic restarts.

## Before 3.0.0

- 2026-07-07: Meilisearch 1.33 → 1.49, with a new volume (`meilisearch_v149`). A full rebuild went from about 2 hours to 15-20 minutes.
- 2026-01-20: Meilisearch 1.9 → 1.33, using less memory.
