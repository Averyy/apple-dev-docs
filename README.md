<p align="center">
  <a href="https://www.xdocs.dev"><img src="https://raw.githubusercontent.com/Averyy/apple-dev-docs/main/landing/og-image.png" width="100%" alt="A long orange race car with import Accelerate on its side, under the words Give your AI all of Apple’s docs."></a>
</p>

<h1 align="center">xdocs</h1>

<p align="center">All of Apple's developer docs for your AI assistant, refreshed twice a week.</p>

<p align="center">
  <a href="https://github.com/Averyy/apple-dev-docs/blob/main/CHANGELOG.md"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fxdocs.dev%2Fhealth&query=%24.version&prefix=v&label=version&labelColor=100d0a&color=fb6701" alt="Version of the live server"></a>
  <a href="https://github.com/Averyy/apple-dev-docs/actions/workflows/scheduled-scrape.yml"><img src="https://img.shields.io/github/actions/workflow/status/Averyy/apple-dev-docs/scheduled-scrape.yml?branch=main&label=docs%20refresh&labelColor=100d0a" alt="Status of the twice-weekly docs refresh"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=dev.xdocs"><img src="https://img.shields.io/badge/MCP_Registry-dev.xdocs%2Fapple--docs-fb6701?labelColor=100d0a" alt="Official MCP Registry: dev.xdocs/apple-docs"></a>
  <a href="https://github.com/Averyy/apple-dev-docs/blob/main/LICENSE"><img src="https://img.shields.io/github/license/Averyy/apple-dev-docs?labelColor=100d0a&color=fb6701" alt="MIT license"></a>
</p>

<p align="center">
  <a href="https://www.xdocs.dev"><b>Website</b></a> |
  <a href="#quick-start"><b>Quick start</b></a> |
  <a href="#tools"><b>Tools</b></a> |
  <a href="https://www.xdocs.dev/coverage/"><b>Coverage</b></a> |
  <a href="https://www.xdocs.dev/llms.txt"><b>llms.txt</b></a> |
  <a href="https://github.com/Averyy/apple-dev-docs/blob/main/CHANGELOG.md"><b>Changelog</b></a>
</p>

xdocs is an MCP server that lets Claude, ChatGPT, Codex, Grok Build and other AI assistants look things up in Apple's documentation instead of guessing from their training. It holds 400K+ pages: 400+ frameworks, the Human Interface Guidelines, release notes and the Swift book.

It's free, and needs no account or API key. Connect to `https://xdocs.dev/mcp`, then ask things like:

- "What replaced NavigationView, and since which iOS?"
- "Is UIScreen.main deprecated?"
- "What does the HIG say about tab bars?"
- "Which entitlement does a CarPlay app need?"
- "Move this app to Swift 6 strict concurrency"
- "What do the App Store rules say about in-app purchases?"

## Quick start

**Claude Code**

```bash
claude mcp add --transport http apple-docs https://xdocs.dev/mcp
```

<details>
<summary><b>Claude Desktop and claude.ai</b></summary>

Settings → Connectors → Add custom connector. Name `apple-docs`, URL `https://xdocs.dev/mcp`.

</details>

<details>
<summary><b>ChatGPT</b></summary>

Plugins → Add → Add custom MCP server, with the URL `https://xdocs.dev/mcp`.

</details>

<details>
<summary><b>Codex</b></summary>

```bash
codex mcp add apple-docs --url https://xdocs.dev/mcp
```

</details>

<details>
<summary><b>Grok Build (formerly Cursor)</b></summary>

Add to `~/.cursor/mcp.json`, or to `.cursor/mcp.json` in one project:

```json
{
  "mcpServers": {
    "apple-docs": {
      "url": "https://xdocs.dev/mcp"
    }
  }
}
```

</details>

<details>
<summary><b>VS Code</b></summary>

[Install in VS Code](https://vscode.dev/redirect/mcp/install?name=apple-docs&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fxdocs.dev%2Fmcp%22%7D), or add to `.vscode/mcp.json`:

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

</details>

<details>
<summary><b>Clients that only run local servers</b></summary>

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

</details>

Claude users can add the [skill file](https://www.xdocs.dev/SKILL.md), which explains the tools.

## What's in it

- **Apple's frameworks:** 400+ frameworks and modules, in Swift and Objective-C, with deprecated APIs marked and their replacements named
- **Web-service APIs:** App Store Connect and others
- **Release notes:** Xcode and every OS
- **Design and review rules:** the Human Interface Guidelines, the App Store Review Guidelines and the app privacy pages
- **Swift:** The Swift Programming Language, and docs.swift.org with the Swift 6 migration guide, Swift Package Manager, Embedded Swift and DocC
- **Packages:** CareKit, MLX Swift, SwiftLog, Swift Argument Parser, Swift Async Algorithms, Swift OpenAPI Generator, Swift Configuration
- **Machine learning:** MLX, Core ML Tools, the Foundation Models Python SDK
- **Tools:** container, SourceKit-LSP, swift-format, Game Porting Toolkit

[Every framework, with its page count](https://www.xdocs.dev/coverage/)

## Tools

All four are read-only.

| Tool | What it does |
|---|---|
| `search_apple_docs` | Searches by words, question, symbol or declaration, with filters for framework and platform |
| `expand_result` | Opens a page in full, by its path or by a symbol name |
| `list_frameworks` | Lists frameworks and documentation sets with their page counts |
| `get_version` | Server version, search status and page count |

A search can be:

- words or a question: `async image loading`, `How do I present a sheet in SwiftUI?`
- a symbol: `NavigationStack`, `Product.purchase`, `@State`, `#Preview`
- a framework and a name: `SwiftUI Button`, `Metal device`
- a type and a member it has or inherits: `UIImageView contentMode`
- a call or a pasted declaration: `onChange(of:)`, `init(from decoder: Decoder)`
- a pattern of one word: `UIView*`, `UI*Controller`

<details>
<summary><b>search_apple_docs: parameters</b></summary>

| Parameter | Default | Notes |
|---|---|---|
| `query` | required | Up to 256 characters |
| `framework` | `""` | A framework or documentation set, in any spelling: `SwiftUI`, `core location`, `HIG`, `Swift-Book`, `App-Store`, `Swift-Org`, `CareKit`. An unknown name searches everything, and the reply says so |
| `platform` | `all` | `ios`, `ipados`, `macos`, `mac catalyst`, `tvos`, `watchos` or `visionos`. Pages that list no OS (Swift book, packages, web-service APIs) always count |
| `limit` | 10 | 1-20 |
| `offset` | 0 | Results to skip |
| `token_budget` | 5000 | Size of the reply, 1000-25000. Results that don't fit are left out |
| `summary_mode` | `false` | `true`: a short summary for each result instead of its content |
| `relevance_threshold` | 0.0 | 0.0-1.0. When nothing reaches it, the three closest are listed |
| `strict_framework` | `false` | Ignored; accepted for older clients |

</details>

<details>
<summary><b>expand_result: parameters</b></summary>

| Parameter | Default | Notes |
|---|---|---|
| `file_path` | required | A path from the search results, the page's URL, or a symbol name (`Button`, `Text.font`, `@State`) |
| `framework` | `""` | Where to look a symbol name up, for names many frameworks share (`List`, `View`) |
| `sections` | none | Up to 20 section names, such as `overview` or `declaration` |
| `part` | 0 | Where to start in a long page. A reply holds about 20K tokens and names the next part |

</details>

`list_frameworks` takes an optional `query` that filters the names. An argument a tool doesn't know is an error.

## Good to know

- **Limit:** 120 requests a minute per IP address. Over it you get HTTP 429 with a `Retry-After` header.
- **Status:** [xdocs.dev/health](https://xdocs.dev/health)
- **Transport:** Streamable HTTP, stateless, with CORS open for clients that run in a web page
- **Privacy:** it never sees your conversations or files. It keeps anonymized searches and usage counts to improve the results: [privacy policy](https://www.xdocs.dev/privacy.html)

## Self-hosting

The server, the search engine and the docs are one Docker image, `ghcr.io/averyy/apple-dev-docs`. It needs about 16 GB of disk. Set-up, settings and development: [mcp-server/README.md](mcp-server/README.md).

## License

The code is [MIT](LICENSE). Apple's documentation is © Apple Inc., for development use only. The open-source projects' docs are under their own licences: [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES).

xdocs is an independent project, not affiliated with, endorsed by or sponsored by Apple Inc. Contact: info@xdocs.dev
