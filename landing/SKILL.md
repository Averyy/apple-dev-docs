---
name: searching-apple-docs
description: Searches Apple developer documentation for Swift, SwiftUI, UIKit, AppKit, and 400+ frameworks, plus docs.swift.org (Swift 6 migration, SwiftPM, Embedded Swift) and Swift Package Index packages such as CareKit, MLX Swift and swift-log. Useful for looking up iOS/macOS/visionOS APIs, checking method signatures, finding platform availability, or debugging Apple framework issues.
---

# Searching Apple Documentation

400K+ pre-indexed pages: Apple's developer documentation (Swift and Objective-C APIs, web-service APIs, release notes), the Human Interface Guidelines, the Swift book, docs.swift.org, Swift Package Index packages, MLX and the App Store Review Guidelines.

## Default Workflow

**Step 1:** Search with summaries first
```
apple-docs:search_apple_docs(
  query: "NavigationStack",
  framework: "SwiftUI",
  summary_mode: true
)
```
→ Results include `Path: documentation/SwiftUI/navigationstack.md`. Without `summary_mode`, each result carries the page's content, and only the results that fit `token_budget` are shown (the reply says how many more). A page over 12 KB shows its best-matching section, after a note giving its `sections` name for `apple-docs:expand_result`

**Step 2:** Expand using the path from results
```
apple-docs:expand_result(
  file_path: "documentation/SwiftUI/navigationstack.md"
)
```

That's it for most lookups. Add complexity only when needed.

## Tool Reference

| Tool | Purpose |
|------|---------|
| `apple-docs:search_apple_docs` | Find symbols, search documentation |
| `apple-docs:expand_result` | Get full documentation for a symbol or path (long pages come in parts) |
| `apple-docs:list_frameworks` | Browse frameworks and documentation sets, with page counts |

## When Search Fails

**No results?**
1. Check the framework name with `apple-docs:list_frameworks`
2. Use exact Apple terminology (e.g., `NavigationStack` not "nav stack")
3. Remove generic words, keep symbol names

**Too many irrelevant results?**
- Add `framework` parameter
- Increase `relevance_threshold` (0.0-1.0)

**Results truncated?**
- Increase `token_budget` (default 5000, max 25000)
- Use `offset` for pagination

**Page comes in parts?**
- A page too long for one response comes in parts: each reply holds as many as fit and ends with a note like `Parts 1-4 of 12 ... pass this file_path with part=5`. Call `apple-docs:expand_result` again with the same path and that `part`, until the note says it's the end of the page
- A search result from a long page shows its part (`Part 3 of 6`): pass `part: 3` to start reading there

**Symbol lookup picks the wrong framework?**
- Pass `framework` to `apple-docs:expand_result` (e.g., `"SwiftUI"`)

**Result marked Deprecated?**
- Its next line says what to use instead (`Deprecated: Use UNNotificationRequest instead.`): use that in new code

## Parameters

### apple-docs:search_apple_docs

| Parameter | Default | Notes |
|-----------|---------|-------|
| `query` | *required* | Use exact symbol names; `@State`, `#Preview`, `Type.member` (`Product.purchase`), a call (`onChange(of:)`) and a pasted declaration (`init(from decoder: Decoder)`) work as written |
| `framework` | all | "SwiftUI", "core location", "HIG", "Swift-Book", "App-Store", "Swift-Org" (docs.swift.org), a package ("CareKit", "swift-log") or its module ("CareKit/CareKitUI"); case, spaces and punctuation are ignored |
| `platform` | all | ios, ipados, macos, mac catalyst, visionos, watchos, tvos. Availability shows that platform's entry, and Deprecated is judged for it (a Swift, DriverKit or summary-only deprecation holds everywhere). Pages that list no OS (Swift book, docs.swift.org, packages, MLX, web-service APIs) are always included |
| `summary_mode` | false | **Use `true` for initial searches**: about 125 tokens a result, so all `limit` results fit |
| `limit` | 10 | 1-20; fewer are shown when they don't fit `token_budget` |
| `offset` | 0 | For pagination |
| `token_budget` | 5000 | 1000-25000 |
| `relevance_threshold` | 0.0 | 0.0-1.0, higher = stricter |

### apple-docs:expand_result

| Parameter | Notes |
|-----------|-------|
| `file_path` | Path from search results (`documentation/SwiftUI/button.md`) or symbol name (`Button`, `@State`, `Product.purchase`) |
| `sections` | Optional: `["declaration", "overview"]` to limit output (taken from the whole page) |
| `framework` | Optional: framework for symbol lookups (`"SwiftUI"`, named as in `apple-docs:search_apple_docs`); use it for common names like `List`, `Text`, `View` |
| `part` | Optional: part of a long page to start from (`5` for the fifth; the reply holds as many parts as fit); without it, the whole page, or from part 1 if it doesn't fit in one response |

**Note:** Symbol-only lookups (e.g., `file_path: "Button"`) can match pages in several frameworks; the result lists the other frameworks. Pass `framework` (e.g., `framework: "SwiftUI"`) or use the full path from search results for precise lookups.

### apple-docs:list_frameworks

| Parameter | Notes |
|-----------|-------|
| `query` | Optional filter on the names: "UI", "Core", "Kit", "swift org" |

## Examples

**Look up a symbol:**
```
apple-docs:search_apple_docs(query: "AsyncImage", framework: "SwiftUI", summary_mode: true)
→ Path: documentation/SwiftUI/asyncimage.md

apple-docs:expand_result(file_path: "documentation/SwiftUI/asyncimage.md")
```

**Check platform availability:**
```
apple-docs:search_apple_docs(query: "RealityView", platform: "visionos")
→ Each result's "Availability" shows only the visionOS entry
```

**Find framework name:**
```
apple-docs:list_frameworks(query: "Core")
→ CoreData, CoreLocation, CoreML, etc.
```
