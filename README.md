# xdocs: Apple docs MCP server

[xdocs](https://www.xdocs.dev) gives Claude Code, Cursor, VS Code and any other MCP client all of Apple's developer documentation: SwiftUI, UIKit, AppKit and 400+ other frameworks and modules, the Human Interface Guidelines, release notes and the Swift book. 400K+ pages, so your AI checks the current docs instead of guessing from its training.

```bash
claude mcp add --transport http apple-docs https://xdocs.dev/mcp
```

- Free, hosted and read-only, with no account or API key
- Refreshed twice a week (Tuesday and Friday)
- [Set-up for other clients](#connect), [every framework it covers](https://www.xdocs.dev/coverage/), or [run it yourself](#running-it-yourself)

Independent project, not affiliated with, endorsed by or sponsored by Apple Inc. Documentation content is © Apple Inc. and provided for development use only.

[![License](https://img.shields.io/badge/license-MIT-brightgreen)](LICENSE)
[![Twice Weekly Scrape](https://github.com/Averyy/apple-dev-docs/actions/workflows/scheduled-scrape.yml/badge.svg)](https://github.com/Averyy/apple-dev-docs/actions/workflows/scheduled-scrape.yml)

## Coverage

- **Apple developer documentation**: 400+ frameworks and modules. Swift and Objective-C/C APIs, including pages Apple lists only in a framework's Objective-C view. Each overload has its own page. Modules Apple nests under an umbrella framework (Intents, simd, Photos, ...) are searchable on their own.
- **Web-service APIs** (App Store Connect API and others) and **Xcode and OS release notes**
- **Human Interface Guidelines**
- **The Swift Programming Language** book and the C++ interoperability guide
- **docs.swift.org**: Swift 6 migration guide, Swift Package Manager and PackagePlugin, compiler diagnostics, Embedded Swift, the Wasm, Android and Linux guides, swiftly, the VS Code extension, swift-java, C++ interop (Cxx, CxxStdlib), DocC, API Design Guidelines
- **Swift Package Index packages** (API reference): CareKit, MLX Swift, MLX Swift LM, Swift Argument Parser, SwiftLog, Swift Async Algorithms, Swift OpenAPI Generator, Swift Configuration
- **MLX** (Python, C++, C, mlx-lm, mlx-data), **Core ML Tools**, the **Foundation Models Python SDK**
- **Apple open-source tools**: container, SourceKit-LSP, swift-format, Game Porting Toolkit (Metal shader converter)
- **App Store Review Guidelines** and Apple's app privacy pages

Deprecated APIs are marked in results, with the replacement Apple names.

## Connect

**Claude Code**

```bash
claude mcp add --transport http apple-docs https://xdocs.dev/mcp
```

**Claude Desktop / claude.ai**: Settings → Connectors → Add custom connector. Name `apple-docs`, URL `https://xdocs.dev/mcp`.

**Grok Build** (`.cursor/mcp.json` or `~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "apple-docs": {
      "url": "https://xdocs.dev/mcp"
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`)

```json
{
  "servers": {
    "apple-docs": {
      "type": "http",
      "url": "https://xdocs.dev/mcp"
    }
  }
}
```

**stdio-only clients**: bridge with `mcp-remote`.

```json
{
  "mcpServers": {
    "apple-docs": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://xdocs.dev/mcp"]
    }
  }
}
```

A skill file for Claude that describes the tools is at [www.xdocs.dev/SKILL.md](https://www.xdocs.dev/SKILL.md).

## Tools

All four tools are read-only. An unknown argument is an error.

### `search_apple_docs`

Searches the docs. Returns one result per page: title, framework, type, availability, path, link, and a summary or the page's content. Without `summary_mode`, only results that fit `token_budget` are shown, and a page over 12 KB shows its best-matching section. A result from a very long page names its part (`Part 3 of 6`).

| Parameter | Default | Notes |
|---|---|---|
| `query` | required | Up to 256 characters |
| `framework` | `""` | Only results from this framework or documentation set (`list_frameworks` lists them), ignoring case, spaces and punctuation: `SwiftUI`, `core location`, `HIG`, `Swift-Book`, `App-Store`, `Swift-Org` (docs.swift.org), a package (`CareKit`, `swift-log`) or its module (`CareKit/CareKitUI`). For a name that isn't in the index, the reply says so and shows results from every framework |
| `platform` | `all` | `ios`, `ipados`, `macos`, `mac catalyst`, `tvos`, `watchos`, `visionos` or `all`: only pages available there. `Availability` shows that platform's entry, and Deprecated is judged for it (a Swift, DriverKit or summary-only deprecation holds everywhere). Pages that list no OS (Swift book, docs.swift.org, packages, MLX, web-service APIs) are always included |
| `limit` | 10 | 1-20. Fewer are shown when they don't fit `token_budget` |
| `offset` | 0 | Results to skip, for paging |
| `token_budget` | 5000 | Response size in tokens, 1000-25000 |
| `summary_mode` | `false` | `true`: a short summary per result (about 125 tokens) instead of its content |
| `relevance_threshold` | 0.0 | Minimum relevance score, 0.0-1.0. When no result reaches it, the three closest are listed |
| `strict_framework` | `false` | Ignored; accepted for older clients |

Query forms:

- Words or a question: `async image loading`, `How do I present a sheet in SwiftUI?` (question words are dropped)
- A symbol name: `NavigationStack`, `URLSession`. A name in lower case matches any case (`color` finds `Color`).
- A framework name in the query searches within it: `SwiftUI Button`, `CareKit OCKTask`, `Metal device` (finds `MTLDevice`)
- `Type.member`: `Product.purchase`, `DispatchQueue.main.async`
- Search for a member the type inherits with `UIImageView contentMode` (UIView's `contentMode`) or `UILabel(frame:)`.
- A call without its default arguments, or a declaration pasted as written: `onChange(of:)`, `product(name:condition:)`, `init(from decoder: Decoder)` (searched as `init(from:)`)
- Swift attributes and macros: `@State`, `@Model`, `#Preview`
- Wildcards, in a one-word query: `*` matches any characters, `?` one (`UIView*`, `UI*Controller`, `Button?`). Matching ignores case; names in the pattern's case come first unless it is all lower case.

### `expand_result`

Returns a page's full text, by path or by symbol name.

| Parameter | Default | Notes |
|---|---|---|
| `file_path` | required | A `Path` from search results (`documentation/SwiftUI/button.md`) or a symbol name (`Button`, `Text.font`, `@State`). A path as Apple writes it works too, with or without `.md`, or the page's URL. Up to 1024 characters |
| `framework` | `""` | Framework to look a symbol name up in, named as in `search_apple_docs` (`SwiftUI`, `CareKit`), for names in many frameworks (`List`, `Text`, `View`). Ignored for paths |
| `sections` | none | Up to 20 section names (`overview`, `declaration`, ...), taken from the whole page. An unknown name is reported with the page's section names |
| `part` | 0 | Part of a long page to start from, from 1. 0: the whole page if it fits, else part 1 |

A reply holds up to about 20K tokens. A longer page comes in parts; each reply says which parts it holds and the `part` to pass for the rest.

### `list_frameworks`

Lists frameworks and documentation sets (`HIG`, `Swift-Book`, packages) with their page counts. `query` (optional, up to 256 characters) keeps the names that contain it, ignoring case and punctuation (`swift org` finds `Swift-Org/…`).

### `get_version`

No parameters. Returns the server version, the search backend's status and the framework and page counts.

## Limits

- **Rate limit**: 120 requests a minute per IP address. Each address in Claude's and ChatGPT's published connector ranges gets 1000 a minute, since all their users share those addresses.
- Only POST requests count. A client on a protocol version before 2026-07-28 also spends one request on `initialize` and one on `notifications/initialized` for each session.
- Over the limit: HTTP 429 with a `Retry-After` header, and `retry_after` in the JSON body, in seconds.
- A request with `Authorization: Bearer <key>` matching the server's API key is not limited.
- The server is stateless: `GET /mcp` answers 405 (there is no SSE stream).
- CORS is open (`Access-Control-Allow-Origin: *`) on `/mcp` and `/health`, so clients running in a web page can connect.
- Status: [xdocs.dev/health](https://xdocs.dev/health) returns JSON with the status, version, document count and when the docs were last updated and indexed.

## Privacy

The hosted server at xdocs.dev needs no account and never sees your conversations, files or memory. It keeps anonymized searches and usage counts to fix problems and improve the results. Privacy policy: [www.xdocs.dev/privacy.html](https://www.xdocs.dev/privacy.html). Self-hosted copies are run by whoever hosts them.

## Running it yourself

The server, Meilisearch and the docs ship as one Docker image (`ghcr.io/averyy/apple-dev-docs`). Setup, configuration, indexing, updating the docs and tests: [mcp-server/README.md](mcp-server/README.md).

## License

- **Code**: MIT ([LICENSE](LICENSE))
- **Documentation content**: Apple's developer documentation is © Apple Inc., for development use only. The open-source projects' documentation (Swift, MLX, CareKit, coremltools, container and the others) is under each project's licence: see [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES).

## Links

- Website: [www.xdocs.dev](https://www.xdocs.dev)
- GitHub: [github.com/Averyy/apple-dev-docs](https://github.com/Averyy/apple-dev-docs)
- Privacy: [www.xdocs.dev/privacy.html](https://www.xdocs.dev/privacy.html)
- Contact: info@xdocs.dev
