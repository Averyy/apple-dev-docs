# xdocs

Public MCP server that searches Apple's developer documentation, live at https://xdocs.dev/mcp: 400+ frameworks and modules, 400K+ pages. A scrape runs every Tuesday and Friday and commits the changed docs.

The stack is Python 3.14 (asyncio, type hints), the official MCP SDK (Streamable HTTP, stateless) and Meilisearch, all in one Docker image. Apple's developer docs are scraped from its JSON API, never from the HTML.

## Before you start

- Run `git pull`: the scrape commits to `main`.
- Read the document for the part you're changing:
  - `mcp-server/README.md`: run, configure, deploy, index, update the docs, test
  - `mcp-server/OPERATIONS.md`: xdocs.dev itself: usage page and logs, rate limits, debugging, rollback
  - `CHANGELOG.md`: what changed when

## Rules

- **Never commit or push without an explicit yes.** A push to `main` deploys to production.
- **No special cases.** A rule that names one framework, symbol or query is wrong; find the general one.
- Every document, this one too, says how things are now. History and dated measurements go in `CHANGELOG.md`, newest first, under the `SERVER_VERSION` they ship in: one short sentence a bullet.
- Removing what Apple removed is automatic. Never make it wait for a person.
- Update existing files before making new ones. Use relative paths in scripts, and logging instead of print.
- Keys and passwords live in environment variables only. Give a new secret a name with KEY, PASSWORD, TOKEN or SECRET in it, so the log reader hides its value.
- The server's log holds callers' addresses. Read it with `local-tools/server_logs.py`, which hides them, or print counts only.
- Tool descriptions and the server's `instructions` say only what the tools do. They never tell the model what to do.

## Where things are

| Path | What |
|---|---|
| `scrape.py`, `scraper/` | Apple frameworks and the DocC sites. `site.py` holds the site settings, `sink.py` sends each page to its folder |
| `scripts/scrape_{swift,hig,mlx}_docs.py` | Swift book; Human Interface Guidelines; MLX, Core ML Tools, other GitHub docs and the App Store pages |
| `scripts/index_to_meilisearch.py` | The indexer. It runs on every container start |
| `mcp-server/apple_docs_mcp.py` | The server: tools, ranking, rate limit, health |
| `mcp-server/usage_stats.py`, `usage_text.py`, `log_reader.py`, `stats_page/` | The private usage page |
| `documentation/`, `.hashes/` | The scraped docs and their hashes. Never edit them by hand |
| `landing/` | `SKILL.md`, `llms.txt`, `robots.txt`, `.well-known/`, and the old landing page: nobody sees it, but the scrape workflow edits it and fails without it |
| `site/` | The website, www.xdocs.dev: its own private repo, ignored here |

## Commands

```bash
# One environment for the server, the indexer, the scrapers and the tests
uv venv --python 3.14 && source .venv/bin/activate
uv pip install -r requirements.txt -r requirements-scrape.txt -r mcp-server/requirements.txt

# Server tests and types
(cd mcp-server && python -m pytest -o addopts= --asyncio-mode=auto tests/test_mcp_server_unit.py \
  tests/test_health_endpoint.py tests/test_startup_check.py tests/test_usage_stats.py)
mypy --ignore-missing-imports mcp-server/apple_docs_mcp.py

# The whole thing in Docker, at http://localhost:8001/mcp
(cd mcp-server && docker compose -f docker-compose.local.yml up --build)
```

Indexer and scraper tests, the search eval and the scrape commands are in `mcp-server/README.md`.

## Easy to get wrong

- **A default lives in four places:** the `os.getenv` call, `mcp-server/Dockerfile`, `mcp-server/docker-compose.yml` and `.env.example`. Docker's value wins over Python's, so change all four. The rate limits are in `docker-compose.local.yml` too.
- **Shared pins:** both `requirements.txt` files pin meilisearch, python-dotenv, rich and PyYAML. Keep them equal, and the client matched to the engine in `mcp-server/Dockerfile`.
- **A release** changes the version in `apple_docs_mcp.py`, `server.json` and `README.md` in `mcp-server/`, and in `landing/.well-known/ai-catalog.json`.
- **A change to what the indexer stores** needs a new `PROCESSOR_VERSION`, which rebuilds the index on the next deploy.
- **The server's port stays on `127.0.0.1`.** On a public address, callers skip the proxy and can dodge the rate limit.
- **Search changes:** compare old and new on the eval sets. `mcp-server/tests/gut_check_queries.json` is a gut check: report its score and read what got worse, but never tune a constant or add a rule to make one of its queries pass.
- **`landing/SKILL.md` is the only copy of the skill.** The website is built from it. Its description is in the third person and its tools have full names (`apple-docs:search_apple_docs`).
- **Privacy:** the owner set the usage page's rules (`mcp-server/OPERATIONS.md`, "Privacy rules"). Ask before loosening one. If a change makes a sentence of the privacy policy untrue, change `landing/privacy.html` and `site/src/privacy.html` and their "Effective" date with it. The policy never names the host or other providers and holds no technical detail.
