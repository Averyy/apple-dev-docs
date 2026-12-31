# Changelog

Release notes for the xdocs MCP server (`mcp-server/`), its indexer and its deployment, newest first. Versions are `SERVER_VERSION` in `mcp-server/apple_docs_mcp.py`; most releases are also a commit titled `MCP server <version>: …` (`git log --grep '^MCP server'`). The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [3.10.3] - 2026-12-31

### Server
- The server's instructions and the descriptions of its tools and arguments no longer carry the source code's line wrapping, which clients that show them as written displayed as lines broken in mid-sentence.
- The server's instructions are rewritten in short sentences and say only what is searched: authentication and rate limits are gone from them. Tool descriptions are worded as before.

## [3.10.2] - 2026-12-30

Every search the usage page listed as gone wrong was run again one by one, and the causes fixed.

### Search
- A word the docs don't have no longer hides the words after it. Meilisearch drops words from the end of a query, never the first, so "NetworkContentFilter ProviderComposedIdentifier Filter URLs" found nothing because of its first word. When nothing or little matches (best ranking score under 0.5, queries of 2 to 10 words), each word is looked up on its own, the ones no page holds are left out, and the reply names them. A framework's name is never left out.
- A name no page has is searched by its longest beginning that is a name (`StatusAppManagedListAppObjectConfigState` finds `StatusAppManagedListAppObject`), else by its words (`GraphMigrationState` finds `StatusAccountListExchangeGraphMigrationStateObject`).
- Every symbol a query names is found, also when its page lacks the other words: "number pad popover iPad text field allowsNumberPadPopover" now returns `allowsNumberPadPopover` first. At most three pages a name.
- Members of a type the query names come right after it: "UIApplication.State inactive interruption" returns the type, then its cases. They could be far down when their own page lacked the rest of the query.
- An article whose whole title (three words or more) is in the query ranks as a named page: "Establishing a token-based connection to APNs provider server authentication key" returns that article first.
- A function typed in its own case goes before a type spelled the same in another: `scrollEdgeEffectStyle` returns the modifier, not `ScrollEdgeEffectStyle`.
- A `framework` that isn't in the index no longer empties the search: the reply says so, suggests names, and shows results from every framework.
- When no result reaches `relevance_threshold`, the reply lists the three closest with their paths.
- `expand_result` opens a path written as Apple writes it: without `.md`, with a call's colons (`convert(_:at:)`), as the page's whole URL, or with other punctuation when one page in that folder has the same letters. For a page that doesn't exist it names the page above it.

### Eval
- 483 real searches from the usage page, old against new: 12 found nothing, now 1; the first result changed in 24. Requests to Meilisearch per search 3.4 → 4.2, median time the same (11-14 ms locally).
- hit@3 / MRR: gut checks 0.821/0.749 → 0.823/0.751, `ios` 0.812/0.744 → 0.814/0.746, `macos` 0.733/0.665 unchanged (one query lower: `DataScannerViewController` isn't on macOS). Golden, dev, holdout, inherited members, how-to and topic questions unchanged with and without `platform`.

### Usage page
- A second search in similar words no longer counts against the first when its first result was already among the first three of the first one: that one had the answer.
- The first start of a new version writes `=== New version 3.10.2, <time> ===` into the four log files, and `/mcp/stats/logs` shows only the lines since then, so a problem already fixed isn't looked into again. `older=1` adds the lines of older versions. Searches have been kept by version since 3.10.0.
- `/mcp/stats/logs` takes the colour codes out of Meilisearch's log. They split its words, and an address right after one wasn't blanked out (none in the newest 5,000 lines).

## [3.10.1] - 2026-12-30

### Usage page
- `GET /mcp/stats/logs` returns the server's own log files (server, indexer, Meilisearch, supervisor), so a problem can be looked into without SSH. Same password and lockout as the usage page. Addresses and the server's keys and passwords are blanked out, and can't be searched for.
- A failed search or page lookup is logged with emails, links and keys taken out of its text, as the usage page already did.

### Deployment
- Supervisor's log (which program exited or restarted, and why) is on the `logs` volume, so it outlasts a deploy: `/data/logs/supervisord.log`, 1 MB and 5 older files.

## [3.10.0] - 2026-12-29

### Search
- A question naming a framework finds that framework's page: "How do I present a sheet in SwiftUI?" returns SwiftUI's `sheet(isPresented:onDismiss:content:)` first (it was fifth, behind StoreKit's `presentMultiSeatDataSharingConsentSheet`). The framework's name now counts among the words its pages hold, and a symbol whose name lacks some of the words is ranked by how much of its own name the question covers.
- A plural finds the thing itself within a framework: "SwiftUI sheets" returns SwiftUI's two `sheet` modifiers first, "UIKit storyboards" `UIStoryboard`, "GameKit leaderboards" `GKLeaderboard`. Only types with exactly that name were looked up, so "SwiftUI sheets" returned an ImagePlayground page and release notes. A framework without such a type now gives its type of that name after a prefix, else its functions of that name. Not its properties: trying those put three properties named `window` first for "AppKit windows". Some of these searches send one or two more requests to Meilisearch ("SwiftUI sheets" 7 to 9).
- A product's name is no symbol. "iPhone Duo", "iPhone camera zoom" and "iPad multitasking" put enum cases named `iPhone` and `iPad` first. A name starting in lower case that is inside more article titles ("Designing for iPhone Duo") than symbols are named so is now searched as a word: `iPhone` is in 14 titles and names 3 symbols, `userInfo` is in 3 and names 78, so it stays a symbol. Looked up in the same multi-search as the other names, at most three a query, so it adds no request.
- `expand_result` opens a page named as a call: `View.onChange(of:)`, `Array.sorted(by:)`, `UIImage(systemName:)`, `onChange(of:)`. It said "not found", though search lists those pages. A package's copy of an inherited symbol is left out.

### Eval
- hit@3 / MRR without `platform`, on the December 15 docs: golden 0.912/0.898 → 0.926/0.900, gut checks 0.810/0.740 → 0.821/0.749 (15 queries rank higher, 2 lower), holdout (part of the gut checks) 0.760/0.737 → 0.800/0.765 (5 higher, none lower), dev 0.847/0.790 → 0.847/0.792, inherited members 0.957/0.921 → 0.957/0.922. With `ios` and `macos`, hit@3 is the same or higher on each of these sets.
- 64 how-to questions written before any change was run: 0.609/0.501 → 0.625/0.534; `ios` 0.594 → 0.625, `macos` 0.547 → 0.531 (hit@3).
- 60 short questions that name a framework and a topic ("SwiftUI sheets", "CloudKit zones"), with their pages written down from the docs folder before any was run: hit@3 0.533 → 0.850, `ios` 0.517 → 0.800, `macos` 0.467 → 0.700. The right page is first for 0.633 of them, up from 0.400 (26 rank higher, 1 lower).
- Still weak, and not fixable by word matching: "request camera permission" (Apple's page says "authorization") and "read heart rate from HealthKit" (`lowHeartRateEvent` first).

### Usage page
- New private page at `https://xdocs.dev/mcp/stats`, served by the MCP server itself: no new container, DNS or proxy change. It shows where the server lets people down (searches that found nothing or probably went wrong, pages it doesn't have, errors, rejected arguments, slow calls, rate limit refusals), then calls, callers, apps, filters, popular words, and releases and restarts. Today, yesterday, 7, 30 or 90 days against the period before.
- New setting `DASHBOARD_PASSWORD` (user `admin`). Blank, the default: no page, and nothing is counted.
- Until now the server counted nothing. Counts and the text of searches are kept for 190 days in `/data/logs/usage.db`. No address is stored. Counting starts with the first deploy that has the password set: there is no earlier history.
- Why it follows searches: questions naming "iPhone" or "iPad" ranked junk first, and nothing showed it. On a local run over the full index, with simulated callers asking 14 such questions among real developer queries, the page flagged searches that name a device (67% went wrong, 28% overall) and the word "iphone" (75%).

### Privacy
- `landing/privacy.html`, effective December 29, 2026, says that searches are kept without anything that identifies the sender, and what is counted. The home page and the README no longer say that nothing is kept.

## [3.9.0] - 2026-12-13

`PROCESSOR_VERSION` 7 triggers one rebuild by swap. The old index serves searches until the swap.

### Search
- A type named with a member it inherits finds the member ("UIImageView contentMode" for UIView's, "NSTextField stringValue" for NSControl's, "VStack frame" for View's). Dotted names (`UIImageView.contentMode`) and calls (`UILabel(frame:)`) work too. `expand_result` also resolves inherited dotted names.
- Search checks the type's own directory first, then superclasses level by level, then protocols. Within a level it prefers the spelling as typed, then the most linked member. "MKMapView frame" finds UIView's without a platform and NSView's with `platform="macos"`.
- The member lookup shares the existing multi-search when possible. An index without `ancestors` searches only the type's own directory.

### Indexer
- The stored `ancestors` field comes from a type's Relationships links. Updates compare it and re-send unchanged files whose tiers changed.
- A local rebuild took 38 minutes on a loaded Mac (407,953 documents, 0 errors).

### Eval
- Hand bench (92 type-plus-inherited-member queries), hit@3 / MRR without `platform`: 0.293/0.246 → 0.957/0.921; with `ios` 0.272 → 0.826, `macos` 0.174 → 0.620 (hit@3). No query ranks lower.
- Golden, dev and holdout: no rank changes on any platform. Gut checks: one change per platform ("hash data with SHA256" puts `hash(data:)` first, `SHA256` second).
- Requests per search: +0.01 to +0.08.

## [3.8.0] - 2026-12-12

`PROCESSOR_VERSION` 6: the first start after the deploy rebuilt the index by swap, about 28 minutes after the container started (407,953 documents); the old index served meanwhile. On production, the golden, dev, holdout and gut-check sets rank every query as the local runs did.

### Search
- A query naming a framework ("Vision framework") also returns its module page.
- Lower-case "vs" and "versus" are dropped from comparison queries.
- Name matching handles punctuation and `@`/`#` sigils; `#selector(...)` and `#keyPath(...)` are unwrapped.
- Calls find their symbol: `UIImage(systemName:)`, `Type.member(labels)`, and calls that leave out default arguments (`product(name:condition:)`; +1 request on a bare lowercase call).
- A pasted Swift declaration is searched as its selector: `init(from decoder: Decoder)` → `init(from:)`.
- Entitlement and Info.plist keys find their page by file name.
- A one-word plural ("optionals") also finds the singular's types.
- Spoken type names ("table view delegate") are looked up in all frameworks, also when a named framework has none ("persistent container" → `NSPersistentContainer`).
- Title words split after an acronym: "document picker" matches `UIDocumentPickerViewController`.
- An identifier inside a longer query ("replacement for NavigationView") is looked up by `api_name` and scores as a full name match; a platform name ("watchOS") doesn't count. Skipped when a named framework has a page titled with it ("HIG TextField" → HIG's "Text fields").
- A member typed after its type ("AsyncImagePhase failure") ranks before the type, when the type's own member of that name is in the results.
- A named framework with no page of the name also returns the outside pages its docs link to, through `linked_by` ("SwiftData #Predicate" → Foundation's `#Predicate`). Off on an index without the field.
- Deprecated pages get no title-words boost, so "How do I schedule a local notification?" no longer ranks `UILocalNotification` second. Naming one still boosts it.
- Ties are ordered by page importance (`imp`). Package copies ("Inherited from…") are hidden when the original is in the results.
- About a third faster, same results: no unused highlight copies, uncompressed replies from a Meilisearch on the same host, and `expand_result`'s symbol searches, a long page's part searches and the spoken-name lookups sent as one `/multi-search` each. Measured 2026-12-12: 25 → 17 ms median in-process; 38 ms median, 173 ms p95 in the local Docker container.

### Indexer
- `imp` field: inbound links from other frameworks ×1000, plus linking pages capped at 999. It is the last ranking rule. The link graph is rebuilt on every start (+12-19 s CPU, indexer peak ~1 GB).
- `linked_by` field (filterable): the frameworks whose pages link to a page (35,005 pairs on 18,410 pages).
- Every update also compares the live documents' `imp`, `linked_by` and inherited `platforms` with the docs (41 paged reads) and re-sends the files that differ; they count toward the 25% rule. Not on a rebuild, a fresh volume, `--dry-run` or `--limit`. A start with no doc changes still queues no task on the live index.
- A page without an Availability list takes its module page's platforms, else none; platforms are no longer guessed from the text. Landing pages with a Framework, Technology or Web Service role are kind `module` (13, such as Kernel, IOKit and SiriKit).
- Pages whose Swift or DriverKit entry is deprecated are flagged (71).
- New `inherited` and `availability` fields; `chunk_index` is filterable.

### Tools
- Each result's Framework line ends with `| Availability: …`. With `platform` set, it shows that platform's entry, and Deprecated is judged for that platform (a Swift, DriverKit or summary-only deprecation holds everywhere).
- A default reply shows a page over 12 KB from its best-matching section (about 6,000 characters, after a note naming the section and its `sections=` key), so a reply fits 3 results instead of 2. Ranking is unchanged.
- `list_frameworks` and `get_version` count pages.
- Tool descriptions are rewritten, and the pydantic `title` keys are stripped from the schemas.

### Fixes
- One `framework` resolver serves every tool: CareKit, Swift-Org, App Store and "Core Location" work.
- `platform` keeps pages that list no platforms (Swift book, docs.swift.org, packages).
- `init?(` and `init!(` are not wildcards.
- `expand_result` reads a section whose heading holds `_` or a double space (`BUILT_PRODUCTS_DIR`), and shows each section under its heading as written.
- A failed rebuild's fallback update no longer applies re-indexing settings to the live index.
- `is_framework_main` is removed: it was wrong on 211 documents and unused.
- `/health` reports `unhealthy` (503) when Meilisearch stops answering after startup; it said `degraded`.
- A Meilisearch error reports the attempts made, not always 3.
- The deployed-server test scripts default to `https://xdocs.dev/mcp`.

### Self-hosting
- An empty `MEILI_SEARCH_KEY` falls back to the master key.
- Deploy (2026-12-13, after the release commit): port 8001 is published on `127.0.0.1` only (was `0.0.0.0`, reachable from the internet around Caddy, Cloudflare and UFW). Caddy reaches the container over the `web` network.

### Eval
- hit@3 / MRR without `platform`, 3.7.0 → 3.8.0: golden 0.912/0.885 → 0.912/0.898, dev 0.763/0.718 → 0.856/0.791, holdout 0.720/0.668 → 0.760/0.737, gut checks 0.751/0.669 → 0.812/0.741.
- hit@3 with `platform=ios`: golden 0.838 → 0.897, dev 0.653 → 0.831, holdout 0.640 → 0.760, gut 0.687 → 0.808. With `macos`: 0.750 → 0.824, 0.593 → 0.746, 0.580 → 0.720, 0.597 → 0.725.
- New `mcp-server/tests/gut_check_queries.json`: 469 realistic queries (168 from the search research, 107 written blind, 194 from two Claude sessions building iOS apps).

## [3.7.0] - 2026-12-10

- Meilisearch 1.60.0 (was 1.49), upgraded in place by the deploy: `deploy.sh` backs the database up, starts the new engine with `MEILI_UPGRADE_DB=true` and deletes the backup once the container serves. The production volume `meilisearch_v149` now holds a v1.60 database.
- Measured locally: the in-place upgrade from v1.49 took 0.2-0.4 s; a full index takes ~6.0 GiB on disk on v1.49 and v1.60 alike; v1.60's engine took ~20% longer than v1.49's in the same local rebuild by swap of 407K documents (2026-12-10). Not yet measured in production.
- The backslash filter workaround is removed.
- The startup log counts documents from the stats.
- Deploy (2026-12-10, after the release commit): every deploy waits until the new container serves (health, a search, a real MCP tool call), else it fails.

## [3.6.0] - 2026-12-10

- The official MCP SDK's `MCPServer` replaces fastmcp.
- Clients on protocol version 2026-07-28 are served.
- Any `Origin` is accepted, with CORS.
- Rate limit 120 POSTs a minute per address (was 60), with the real `Retry-After`. `GET /mcp` and OAuth discovery probes no longer count.
- Why 120: in 2026-11/12, at 60 a minute, the refused were 27 single addresses, the top 10 with 89% of refusals, most a little over 60 a minute in bursts; no platform address was ever refused. 83% of refusals were `POST /mcp`; the 100+-a-minute bursts were all `POST /mcp` (an agent's client retrying a 429 at once); the rest were `GET /mcp` and OAuth discovery probes.
- Python 3.14.

## [3.5.3] - 2026-11-18

- Connectors Directory readiness, privacy policy, platform rate limit.

## [3.5.2] - 2026-10-28

- `expand_result`'s sections read only the current DocC layout, which every page has since the 2026-10-28 scrape re-rendered them (render version 4): the older layout's rule, a level-2 section also ending at a `####` heading, is gone. The 3.5.0 notes named that layout's render version 5; it is 4.

## [3.5.1] - 2026-10-27

- A lowercase word with a framework finds the type it names without its prefix ahead of same-named members (Metal device → MTLDevice, AppKit color → NSColor), and a plural word before it is also tried singular (Contacts store → CNContactStore).
- The results note names the types that matched in their own spelling.

## [3.5.0] - 2026-10-26

- `@State`, `@Model` and `#Preview` find the type, macro or attribute.
- `Type.member` queries (`Product.purchase`) find the member.
- A framework named in the query no longer hides pages that don't repeat its name.
- A deprecated page sorts after the pages it ties with.
- Long pages point at the part that matches.
- Titles holding the query's words rank a little higher.
- A type typed without its prefix (UIKit Button) finds it.
- Links to a preferred overload open its group page.
- `expand_result` reads sections in the new heading layout.
- The indexer rebuilds by swap when the live index lacks an indexed field (indexer version 5).

## [3.4.3] - 2026-10-26

- Summary results show local links as `expand_result` hints and never cut a link in half.
- Result links are valid markdown: URLs with spaces or unpaired parentheses are percent-encoded, and the scrapers encode the URLs they build from file names.
- A page without a top-level heading gets a title.
- Clearer replies for an unknown framework, an invalid platform and unknown sections.
- The index keeps every framework value (indexer version 4: the next start rebuilds by swap).

## [3.4.2] - 2026-10-26

- Docs and `/health` defaults for the corpus after Batch 4 (400+ frameworks and modules, ~404K documents): healthy from 363,000 documents, indexing progress against 404,000.

## [3.4.1] - 2026-10-26

- Equally relevant pages go the shallower path within their framework first, then the shorter.

## [3.4.0] - 2026-10-20

- Deprecated pages are marked in results with what to use instead, and rank lower when only their deprecation summary holds the query's words.
- The indexer flags deprecated pages (`deprecated`, `deprecation`; `PROCESSOR_VERSION` 3, one rebuild by swap).
- Search hints drop the `./` and `../` of file-relative links.

## [3.3.0] - 2026-10-20

- Local links become `expand_result` paths.
- Sections keep their subsections.
- Spaced names find the type or framework they spell.
- Replies stay within `token_budget`.

## [3.2.0] - 2026-10-19

- Rebuilds by swap with the live index serving throughout.
- Every Meilisearch task is checked.
- Image completeness and disk checks.
- Byte-exact chunks and metadata fixes.
- Whole-page `expand_result` in parts.
- Wildcard listing and better ranking.
- `landing/SKILL.md` is the single source of the skill.

## [3.1.0] - 2026-10-02

- `expand_result` takes a `framework` argument for ambiguous symbols, with a note naming other matches.
- The no-op `strict_framework` is deprecated.
- SKILL.md, the landing page and the READMEs are updated.

## [3.0.2] - 2026-10-02

- Replies stay within `token_budget`.
- Code blocks cut by truncation are closed.
- Wildcard examples that work.

## [3.0.1] - 2026-10-02

- Questions with `?` search as text.
- Exact token-budget pagination; the budget applies to the first result.
- Honest totals.
- Lowercase symbols and exact-case symbol matching in `expand_result`.
- `serverInfo` carries the version.
- Health and rate-limit docs fixed.

## [3.0.0] - 2026-10-01

- Wildcard ReDoS fixed.
- Inputs are capped.
- The shared `choose_framework`/`current_framework` state is removed.
- Untruncated expand paths.
- `ToolError` results.
- Text-only output.
- Framework cache TTL.
- No periodic restarts.

## Before 3.0.0

- 2026-07-07: Meilisearch v1.33 → v1.49 (arch-aware checksum-pinned binary, app-level healthcheck). The engine change needed a fresh volume, named `meilisearch_v149` after it, and a full reindex. A full rebuild went from ~2 hours on v1.33 to ~15-20 min on v1.49 (measured in production, 322K+ documents).
- 2026-01-20: Meilisearch v1.9 → v1.33 with memory optimizations.
