#!/usr/bin/env python3
"""
Apple Docs MCP Server - Native HTTP Implementation

MCP server for Apple Developer Documentation with Meilisearch backend.
Uses Streamable HTTP transport for stateless operation.

Usage:
    python apple_docs_mcp.py --port 8000

For STDIO clients, use mcp-remote: npx -y mcp-remote https://xdocs.dev/mcp
"""

import os
import sys
import re
import difflib
import fnmatch
import ipaddress
import json
import posixpath
import secrets
import time
import logging
import math
import unicodedata
from collections import defaultdict
from typing import Annotated, Callable, Dict, Hashable, Iterable, List, NamedTuple, Optional, Any, Tuple, TypeVar
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from pydantic import Field

# Load environment variables
from dotenv import load_dotenv
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(env_path)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)
# The SDK logs "Terminating session: None" at INFO after every stateless POST: a line with
# no information that would fill the log files
logging.getLogger("mcp.server.streamable_http").setLevel(logging.WARNING)

# Import meilisearch
try:
    import meilisearch
    import requests  # the Meilisearch client's own HTTP library; /health catches its errors
except ImportError:
    logger.error("meilisearch not installed. Run: pip install meilisearch")
    sys.exit(1)

# The MCP SDK: MCPServer serves the tools
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations

import usage_stats
import usage_text

# =============================================================================
# CONFIGURATION
# =============================================================================

MEILISEARCH_URL = os.getenv("MEILI_HTTP_ADDR", "http://localhost:7700")
# An empty MEILI_SEARCH_KEY is unset (docker-compose.yml passes it even when it isn't), so the master key serves
MEILISEARCH_API_KEY = os.getenv("MEILI_SEARCH_KEY") or os.getenv("MEILI_MASTER_KEY", "")
INDEX_NAME = "apple-docs"
SERVER_VERSION = "3.10.4"
HTTP_PORT = int(os.getenv("HTTP_PORT", "8000"))
BUILD_TIME = os.getenv("BUILD_TIME", "unknown")
DOCS_UPDATED = os.getenv("DOCS_UPDATED", "unknown")

# Host header validation (HostGuard: 421 for any other Host, the DNS rebinding protection)
# localhost/127.0.0.1/::1 are always allowed; these are additional public hostnames
_DEFAULT_ALLOWED_HOSTS = "xdocs.dev,www.xdocs.dev"
ALLOWED_HOSTS = [h.strip() for h in os.getenv("ALLOWED_HOSTS", _DEFAULT_ALLOWED_HOSTS).split(",") if h.strip()]
if not ALLOWED_HOSTS:
    # An empty list would 421 all public traffic (localhost-only) — fail safe
    logger.warning("ALLOWED_HOSTS is empty; falling back to defaults %s", _DEFAULT_ALLOWED_HOSTS)
    ALLOWED_HOSTS = [h.strip() for h in _DEFAULT_ALLOWED_HOSTS.split(",")]

# Rate limiting config
MCP_API_KEY = os.getenv("MCP_API_KEY", "")
# 120 since 3.6.0 (was 60): in 2026-11/12 the refused were a few single addresses, most a
# little over 60 a minute in bursts; the server sustains far more (see PLATFORM_RATE_LIMIT)
RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "120"))

# Claude.ai and ChatGPT call connectors from their own servers, so every one of their users
# reaches us from a shared pool of published addresses, never their own. An address in
# those pools gets this per-minute limit instead: it only protects the server (about half
# of what it sustains), since no single user could reach it
PLATFORM_RATE_LIMIT = int(os.getenv("PLATFORM_RATE_LIMIT", "1000"))
# Anthropic's outbound ranges (platform.claude.com/docs/en/api/ip-addresses: they don't
# change without notice), comma-separated
PLATFORM_CIDRS = os.getenv("PLATFORM_CIDRS", "160.79.104.0/21,153.61.208.0/20")
# OpenAI's ChatGPT connector ranges, which OpenAI changes over time: CI downloads the current
# https://openai.com/chatgpt-connectors.json into the image on every build, and the copy
# committed beside this file is the fallback
OPENAI_RANGES_FILE = os.getenv("OPENAI_RANGES_FILE", str(Path(__file__).parent / "chatgpt-connectors.json"))

DASHBOARD_PASSWORD = os.getenv("DASHBOARD_PASSWORD", "")
LOG_PATH = os.getenv("LOG_PATH", str(Path(__file__).parent / "logs"))

# Token optimization settings
MAX_TOKEN_BUDGET = 25000

# Largest expand_result reply, in estimate_tokens units (~4 characters per token). Claude
# Code's default cap on an MCP tool's output is 25,000 tokens, and code-heavy pages
# tokenize denser than 4 characters per token, so this leaves room under it. A longer
# page comes in parts, its indexed chunks (each at most ~52 KB, ~13K tokens): a reply
# holds as many whole parts as fit under it.
EXPAND_TOKEN_CAP = 20000

# The fields expand_result reads from each document (chunk) of a file. index_gen is the
# indexer run that sent it (scripts/index_to_meilisearch.py: INDEX_GEN_ATTRIBUTE).
EXPAND_FIELDS = ["title", "content", "framework", "kind", "url", "file_path",
                 "chunk_index", "total_chunks", "index_gen"]

# Documents fetched for one file at first (the largest file has ~20 chunks); a file with
# more is fetched again with its total
FILE_CHUNKS_LIMIT = 100

# Display names of the hosts the indexed docs come from; a result link from any other host
# is labelled with the host itself
LINK_HOST_NAMES = {"developer.apple.com": "Apple Developer", "github.com": "GitHub"}

# The characters a result link's URL holds as they are (link_url): RFC 3986's reserved ones
# and "%", so its delimiters and escapes stay, as the scrapers encode the URLs they build
# (scripts/utilities/source_policy.py encode_url) and a DocC page's footer
# (scraper/utils/links.py markdown_url, the same rule as link_url)
URL_SAFE_CHARACTERS = "!#$%&'()*+,/:;=?@[]~"

# The platforms a search filters on: the values the indexer gives a page's platforms
# (scripts/metadata_extractor.py platform_mappings), matched ignoring case
PLATFORMS = ("iOS", "iPadOS", "Mac Catalyst", "macOS", "tvOS", "visionOS", "watchOS")

# A group of a page's availability line (platform_availability): the platforms' names, then what
# they share, the version ("16.0+"), beta mark or deprecation
AVAILABILITY_GROUP_PATTERN = re.compile(r"(?P<names>.*?)(?P<rest>(?: \d[^\s+]*\+| \((?:beta|deprecated)).*)?$")

# A summary_mode result's overview is cut to this many characters (summary_text)
SUMMARY_CHARS = 400
# A result's content over twice this many bytes (DISPLAY_WINDOW_BYTES) shows the part of the
# page that best matches the query, not its start (windowed_content): its sections are merged
# into windows of at most this many bytes, and the window chosen is shown from its start, cut
# to this many characters (about 1,500 tokens: a default reply holds about three such results).
# A page of up to twice this size shows whole, as before
DISPLAY_WINDOW_BYTES = 6000
# Close framework names a search for an unknown framework suggests (difflib), and the
# sections an expand_result naming one its page doesn't have lists before "and N more"
FRAMEWORK_SUGGESTIONS = 3
SECTIONS_LISTED = 30

# The docs the index is built from (the image's copy, /data/documentation; outside it, the
# checkout's documentation/ beside mcp-server/): a page's local links are resolved against
# them (transform_internal_links). The image's docs are the ones its start indexes, so until
# that update or rebuild is in, a link can name a page the live index doesn't hold yet
DOCUMENTATION_PATH = os.getenv("DOCUMENTATION_PATH", str(Path(__file__).parent.parent / "documentation"))

# A markdown link to a local page. Its text may hold brackets two levels deep (a Topics
# link to `var locations: [Accessory.LocationName]`); its destination is a .md path,
# percent-encoded or not, and may end with a #fragment
LOCAL_LINK_RE = re.compile(r'\[((?:[^\[\]]|\[(?:[^\[\]]|\[[^\[\]]*\])*\])*)\]\(([^)\s]+?\.md)(#[^)\s]*)?\)')
# A destination with a URL scheme (https://github.com/…/0001-keywords.md) is no local link
URL_SCHEME_RE = re.compile(r'[A-Za-z][A-Za-z0-9+.-]*://')
# Any markdown link or image, its text holding brackets two levels deep and its destination
# balanced parentheses; and one whose destination a text's end left unclosed (an indexer
# before PROCESSOR_VERSION 4 cut an overview at 500 characters, wherever that fell):
# summary_text never shows one in half. Only from "](" on: a "[" alone may open a range
# ("[min, max)") or a command's options ("[--disable-sandbox]")
MARKDOWN_LINK_RE = re.compile(r'!?\[(?:[^\[\]]|\[(?:[^\[\]]|\[[^\[\]]*\])*\])*\]\((?:[^()\s]|\([^()\s]*\))*\)')
UNCLOSED_LINK_RE = re.compile(r'!?\[(?:[^\[\]]|\[(?:[^\[\]]|\[[^\[\]]*\])*\])*\]\([^)\s]*$')
# A heading line of a page (expand_result's sections), and a code fence's line
HEADING_LINE_RE = re.compile(r'^(#{2,6})[ \t]+(.+?)[ \t]*$', re.MULTILINE)
FENCE_RE = re.compile(r'^[ \t]*(`{3,}|~{3,})')

# Search ranking (calculate_relevance_score): Meilisearch's _rankingScore, scaled into
# 1 - TITLE_BOOST_MAX, plus a boost for a page whose title is the name the query asks for.
# Meilisearch scores a type and every method named after it alike (URLSession and
# urlSession(_:didReceive:) both match the word exactly), so the title decides between them.
# A name typed all in lower case ("color", "accessibility") says nothing about case, so
# every page titled so gets the exact boost, and the more general page comes first (Color
# the type, not the color properties of hundreds of types).
TITLE_BOOST_MAX = 0.2
TITLE_EXACT_BOOST = 0.2  # the title is the name, case and all (any case for a lowercase name)
TITLE_NOCASE_BOOST = 0.15  # the same but for case
TITLE_FUNCTION_BOOST = 0.1  # a function of that name: name(...)
# A query that is one identifier-shaped token with a dot or hyphen
# ('com.apple.developer.associated-domains', an entitlement or Info.plist key) names the page
# whose file is that name: the title says what it is for, not its key (calculate_relevance_score)
FILE_NAME_QUERY_RE = re.compile(r"[A-Za-z0-9_]+(?:[.\-][A-Za-z0-9_]+)+")
# A symbol page (not an article) named by one word of a longer query, a word typed with a
# capital as a symbol name is ("Concurrency Task", "date formatting DateFormatter",
# "Core Graphics CGPoint"): Meilisearch ranks the articles holding more of the words
# first, while the query asks for the symbol. Not the first word of a query that reads as
# a sentence when only its first letter is a capital: that may just start the sentence
# ("Color picker in SwiftUI")
NAMED_SYMBOL_BOOST = 0.1
QUOTED_TITLE_WORDS_MIN = 3
# The punctuation around a word that names a symbol ('~Copyable', 'Sendable,', '(View)'),
# left off when it is compared with api_names (named_symbol_boost)
NAME_EDGE_CHARS = "~!?.,:;()[]{}\"'`"
CALL_IN_QUERY_RE = re.compile(r"([A-Za-z_]\w*)\(((?:[^()]|\([^()]*\))*)")
# A deprecated page whose deprecation summary (the indexer's deprecation) holds every word
# of the query ranks with its Meilisearch score scaled by this, unless the query names it
# (a title or named-symbol boost): the summary tells what to use instead, so it holds the
# words of the replacement's task ("Use the UNUserNotificationCenter class to schedule
# local notifications instead" on five UIKit methods), and they matched there, not the
# page's own text. Meilisearch scores the pages a query matches within a few hundredths
DEPRECATED_RANKING_FACTOR = 0.9
# The kinds of pages that aren't symbols (scripts/metadata_extractor.py: a page without a
# **Kind** line, by its **Role** line in ROLE_KINDS, else an article)
NON_SYMBOL_KINDS = ("article", "collection", "sample-code")
# A multi-word query no title boost applies to (a task, "tab bar design guidelines",
# "Keychain store password"): Meilisearch has no length normalization and ranks a title
# match only after proximity, so long pages holding every word somewhere (release notes,
# sample code lists, technotes) outrank the page whose title holds them. A page whose
# title holds at least TITLE_WORDS_MIN_SHARE of the query's words (QUESTION_STOP_WORDS
# left out, at least two) gets TITLE_WORDS_BOOST times that share: small, so an exact
# name (TITLE_FUNCTION_BOOST and up) still decides. A symbol's title is its api_name
# only (not its argument labels or its type's name, which hold everyday words). Words
# match with a short ending (TITLE_WORD_ENDING: bar/bars, request/requesting) when the
# shorter has TITLE_WORD_MIN letters.
TITLE_WORDS_BOOST = 0.05
TITLE_WORDS_MIN_SHARE = 0.5
TITLE_WORD_MIN = 3
TITLE_WORD_ENDING = 3
# A Swift attribute, property wrapper or macro written as used ('@State', '@MainActor',
# '#Preview'): Meilisearch reads '@' and '#' as separators, so the query's names are
# compared without them (strip_sigils), and such a name can only be a type (a property
# wrapper, result builder or global actor) or a macro (sigil_kinds), or a built-in
# attribute the Swift book documents ('@escaping', '@objc': ATTRIBUTE_SEARCH_WORD)
SIGIL_RE = re.compile(r"(?<!\S)[@#](?=\w)")
ATTRIBUTE_SEARCH_WORD = "attribute"
# A member written after its type ('Product.purchase', 'DispatchQueue.main.async'): its
# page is under the type's directory, which Apple suffixes with the symbol's language and
# kind when two symbols share the name ('text-swift.struct', 'uicontentunavailable
# configuration-c.class')
DOTTED_NAME_RE = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+")
# The most dotted names of one query looked up (two searches each)
DOTTED_NAMES_MAX = 3
KIND_DIRECTORY_SUFFIX_RE = re.compile(r"-(?:swift|c|objc)\.[a-z.]+$")
# A prefixed type typed without its prefix ('Button' in UIKit for UIButton, 'Metal device'
# for MTLDevice, 'Speech recognizer' for SFSpeechRecognizer): the indexer's
# api_name_unprefixed (scripts/metadata_extractor.py). Looked up within a framework the
# search filters on or the query names, where few types share it; for a name typed as words
# ('table view delegate' -> UITableViewDelegate), also in every framework when none is
# given or named, or when the ones named have no page by the name ('persistent container':
# 'container' is a framework's name, NSPersistentContainer is CoreData's), since the
# spelling of several words is shared by few types (a name of one word, 'Button', is
# looked up only within a framework: it names too many). Ranked as a
# title that is the name but for case (TITLE_NOCASE_BOOST) with a full score: after a
# page titled with the name itself, before every other page. A one-word name typed in
# lower case says nothing about case (TITLE_EXACT_BOOST for every page titled so), and so
# nothing about a prefix either: the types named so, with a prefix or without, rank as high
# as the best page titled with the name, and the more general page comes first, as for
# the name alone ('Metal device': MTLDevice before the device properties of Metal's types;
# 'Foundation url': URL before the url properties; 'Foundation data': Data, then NSData:
# level_types). Words typed before the last are also looked up in the singular, as a
# compound name has them ('Contacts store' -> CNContactStore, 'Photos library' ->
# PHPhotoLibrary: singular_compound)
UNPREFIXED_NAME_FIELD = "api_name_unprefixed"
UNPREFIXED_NAME_BOOST = TITLE_NOCASE_BOOST
# The frameworks whose pages link to a page, the indexer's linked_by (scripts/index_to_meilisearch.py:
# LINKED_BY_ATTRIBUTE; the framework values of the linking pages in other frameworks, on the pages
# of a name every one of them, so a type's macro has its links). A framework named with a page of
# some type ('SwiftUI @Query', 'SwiftData #Predicate', 'SwiftUI UIView') that it has no page of
# also brings the pages of that name it links to (NamedPages.join_linked); an index built before
# the field has none of them
LINKED_BY_FIELD = "linked_by"
# The importance of a page, from the pages that link to it: the indexer's imp
# (scripts/index_to_meilisearch.py: IMPORTANCE_ATTRIBUTE; the number of other frameworks
# that link to it * 1000 + the number of pages that do, up to 999). The index ranks pages that
# tie on every text rule by it, and rank_hits and pick_symbol use it to choose among pages
# of one name ('init(from:)' names 388 pages, Decodable's the one most linked). Not a ranking
# signal otherwise: in the sort key it lost three dev queries
IMPORTANCE_FIELD = "imp"
# Whether a page is a package's copy of an inherited symbol (6,996 pages of the Swift Package
# Index and docs.swift.org, no first-party page), as the indexer finds it from its overview
# (scripts/metadata_extractor.py: INHERITED_OVERVIEW_PREFIX): its text is the original's
INHERITED_FIELD = "inherited"
ANCESTORS_FIELD = "ancestors"
# A file name ending in a DocC disambiguation suffix ('init(_)-1a4oh.md', 'frame-2ifgd.md'):
# a symbol's name (no '-': an article's name is words joined by '-', 'init-action-label')
# and a hash of 4-6 lowercase letters and digits, which holds a digit unless the name is a
# function's ('tab-bars' is an article's name). A link to an overload the scraper didn't
# write (without_disambiguation)
DISAMBIGUATION_SUFFIX_RE = re.compile(r"^([^/-]+)-([a-z0-9]{4,6})\.md$")
ARGUMENT_LABELS_RE = re.compile(r"\((?:[^():/]*:)+\)")
RETRIED_WORDS_MAX = 10
NAME_PART_MIN = 3
PART_MATCHED_RANKING = 0.5
HELD_WORD_RANKING = 0.1
NAMED_TYPES_MAX = 3
NAMED_PAGES_MAX = 3
FRAMEWORK_PLACE = 3
CLOSEST_SHOWN = 3
NEAR_PATHS_MAX = 200

# A question ("What is NavigationStack?", "How do I present a sheet in SwiftUI?") is
# searched without its question and function words: every word must match, and pages
# holding "what", "is", "how", "do" and the subject close together (release notes, long
# articles) outranked the subject's own page. Only for a question (several words, ending
# with "?", or starting with one of QUESTION_START_WORDS followed by another of
# QUESTION_STOP_WORDS), since some of these words are Swift keywords a plain query
# searches for ("is operator", "for in", "do catch"), and titles start with them too
# ("What’s New").
QUESTION_START_WORDS = frozenset({"what", "what's", "whats", "how", "why", "when", "which", "who", "whose"})
QUESTION_STOP_WORDS = frozenset({
    "what", "what's", "whats", "how", "why", "when", "where", "which", "who", "whom", "whose",
    "is", "are", "was", "were", "be", "been", "am", "do", "does", "did", "can", "could", "should",
    "would", "will", "shall", "may", "might", "must",
    "i", "me", "my", "we", "us", "our", "you", "your", "it", "its", "they", "them", "their",
    "a", "an", "the", "this", "that", "these", "those",
    "to", "of", "in", "on", "at", "by", "for", "with", "from", "into", "about", "between", "and", "or",
})

# The "vs" of a comparison ("opaque types some vs any"): a word no page's name holds, which
# only lowers the rank of the pages holding the names; searched without it (question_terms)
# when it is written in lower case (the "VS" of "VS Code" is a name) and two other words
# remain. A selector or key path written as used in Swift ('#selector(getter: UIView.frame)')
# is searched by the name it holds
COMPARISON_WORDS = ("vs", "versus")
SELECTOR_RE = re.compile(r"\s*[#@](?:selector|keyPath)\(\s*(?:(?:getter|setter)\s*:\s*)?(.+?)\s*\)\s*")
# 'init?(' and 'init!(' are Swift's failable initializers, not wildcards: 'init(' for the search
FAILABLE_INIT_RE = re.compile(r"\binit[?!](?=\()")
# A call written as in Swift: 'Type(args)' and 'Type<Generic>(args)' name the type's initializers,
# 'Type.member(args)' (also 'Type.init(args)') the member's pages under the type
# (NamedPages.join_call). The arguments' labels are what the call writes before each ':'
# ('UIImage(systemName: "star")'), '_' for an argument with none, so the labels of a
# call are those of the page's title ('init(systemName:)', 'init(_:)')
# (no space before the '<' or '(': Swift writes none, and "Button (SwiftUI)" is no call)
CALL_RE = re.compile(r"\s*([A-Za-z_]\w*)(?:<(?:[^()]|\([^()]*\))*>)?\((.*)\)\s*")
MEMBER_CALL_RE = re.compile(r"\s*([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)\.([A-Za-z_]\w*)\((.*)\)\s*")
SIGNATURE_LABELS_RE = re.compile(r"\s*(?:[A-Za-z_]\w*\s*:\s*)+")  # 'systemName:', '_:id:content:'
# A Swift declaration pasted as the query ('init(from decoder: Decoder)', 'func tableView(_ tableView:
# UITableView, cellForRowAt indexPath: IndexPath) -> UITableViewCell') is searched as the selector it
# declares ('init(from:)', 'tableView(_:cellForRowAt:)': declaration_selector): optional attributes and
# lowercase modifiers ('@objc', 'override'; a capitalised word is a type the query names, so the query
# is no bare declaration), 'func name' or 'init' ('init?', 'init!'), the parameter clause, then only
# effects and one result type (result_type_end) and nothing after it
DECLARATION_HEAD_RE = re.compile(
    r"^\s*(?:@\w+(?:\([^()]*\))?\s+|[a-z]+\s+)*?(?:func\s+([A-Za-z_]\w*)|(init)[?!]?)\s*(?:<[^()]*>)?\s*\(")
DECLARATION_TAIL_RE = re.compile(r"\s*(?:(?:async|throws|rethrows|reasync)\b\s*)*(->)?")
RESULT_TYPE_PREFIX_RE = re.compile(r"\s*(?:(?:some|any)\s+)?")
RESULT_TYPE_SUFFIX_RE = re.compile(r"\.[A-Za-z_]\w*|[?!]")
PARAMETER_TWO_NAMES_RE = re.compile(r"^\s*([A-Za-z_]\w*)\s+[A-Za-z_]\w*\s*:(?!:)")  # 'from decoder: Decoder'
PARAMETER_ONE_NAME_RE = re.compile(r"^\s*([A-Za-z_]\w*)\s*:(?!:)")  # 'name: String'
# The most types of one name whose initializers are looked up (a name like 'View' is a
# type of many frameworks: file paths in one filter are limited, MAX_FILTER_VALUE_BYTES each)
CALL_TYPES_MAX = 8
# A plural name's singular, as a type has it ('Swift optionals' -> Optional, 'TipKit tips'
# -> Tip): the types so named score as that name times this, below a page titled with the
# plural itself and above one titled so but for case (NamedPages.join_singular)
SINGULAR_FACTOR = 0.97
# The relevance of a page a call names with its labels: a full score, as a title that is the name
CALL_RELEVANCE = round((1 - TITLE_BOOST_MAX) + TITLE_EXACT_BOOST, 6)
# The relevance of one whose title has more labels than the call ('init(_:red:green:blue:opacity:)'
# for 'Color(red:green:blue:)'): a title that is a function of that name
CALL_LABELS_RELEVANCE = round((1 - TITLE_BOOST_MAX) + TITLE_FUNCTION_BOOST, 6)

# A wildcard pattern that starts with this many literal characters ('UI*Controller') is
# matched against the pages whose api_name starts with them (ignoring case), besides the
# top matches for its literal text. At most WILDCARD_NAME_LIMIT names are listed, and the
# result says when there were more. On the full index (325K documents) a type prefix lists
# a few thousand ('CL' 3,880, 'MT' 3,602, 'NS' 2,733, 'UI' 1,173), but the commonest
# lowercase prefixes list more ('se' 7,955, 'co' 8,760, 're' 17,666, 'in' 30,268, of
# which 'init', every initializer's name, 24,350), and their patterns take ~0.1-0.5 s
# (up to ~1 s on a cold cache) against ~20-70 ms for a type prefix's.
WILDCARD_PREFIX_MIN = 2
WILDCARD_NAME_LIMIT = 10000

# expand_result's symbol lookup (symbol_candidates): candidates per search, one per page;
# also the most types a one-word search adds (search_apple_docs). Meilisearch scores every
# page named "data" alike (a property of hundreds of types, and Foundation's Data), so its
# top matches for the name alone often miss the type.
SYMBOL_CANDIDATES = 100
PRODUCT_NAME_TITLES = 10
PRODUCT_NAMES_MAX = 3
# Kinds that are types (scripts/metadata_extractor.py kind_mappings): a type is preferred
# over members of the same name (SwiftUI's Text struct over AVCaption.Ruby's text)
TYPE_KINDS = ("class", "struct", "enum", "protocol", "actor", "typealias", "union", "type", "namespace")
TYPE_KINDS_FILTER = "kind IN [" + ", ".join(f'"{kind}"' for kind in TYPE_KINDS) + "]"
FUNCTION_KINDS = ("method", "function", "macro")
# The kinds a name written '@Name' can be (SIGIL_RE): a property wrapper or result
# builder (a struct, class or enum, or a typealias of one: Foundation's Published), a
# global actor (MainActor), or an attached macro; never a protocol or a C type. A name
# written '#Name' is a freestanding macro (sigil_kinds)
ATTRIBUTE_KINDS = ("class", "struct", "enum", "actor", "typealias", "macro")
MACRO_KINDS = ("macro",)
# Frameworks the "also matches pages in" note names before "and N more"
AMBIGUITY_FRAMEWORKS_SHOWN = 8

# Meilisearch (v1.49 and v1.60) never matches a filter string longer than this
# (MAX_FACET_VALUE_LENGTH = 500 - 32 bytes), so longer file paths can't be looked up. It
# measures the value normalized (filter_value_bytes), as the indexer checks it
# (scripts/index_to_meilisearch.py)
MAX_FILTER_VALUE_BYTES = 468

# Health check thresholds
MINIMUM_EXPECTED_DOCS = int(os.getenv("MIN_EXPECTED_DOCS", "363000"))
EXPECTED_FULL_INDEX_SIZE = int(os.getenv("EXPECTED_FULL_INDEX_SIZE", "404000"))

# Meilisearch connection settings
MEILI_TIMEOUT = int(os.getenv("MEILI_TIMEOUT", "10"))  # seconds
MEILI_MAX_RETRIES = int(os.getenv("MEILI_MAX_RETRIES", "2"))

# =============================================================================
# GLOBAL STATE
# =============================================================================

# Meilisearch connection (initialized on startup)
meili_client: Optional[meilisearch.Client] = None
meili_index: Optional[Any] = None
# For multi-searches only (safe_multi_search): a client no GET goes through, since a GET
# drops the Content-Type of the headers a client's requests share (see health_check), and
# meili_client's health check is a GET
meili_search_client: Optional[meilisearch.Client] = None

# Framework cache (refreshed after the TTL, so counts taken while the index
# was still building don't stick for the life of the process)
_frameworks_cache: Optional[Dict[str, int]] = None
_frameworks_cache_time: float = 0
_frameworks_cache_ttl: float = 300.0  # seconds

# The live index's filterable attributes (filterable_attributes), refreshed after the
# framework cache's TTL: a rebuild by swap brings a new indexer's fields
_filterable_cache: Optional[List[str]] = None
_filterable_cache_time: float = 0
# After a failed read, when to try again (the error is logged once until a read succeeds)
_filterable_retry_at: float = 0
_filterable_failing = False
FILTERABLE_RETRY_SECONDS = 30.0

# The directories of a docs root by lowercased name, per root (framework_dirs)
_framework_dirs: Dict[str, Dict[str, str]] = {}

# =============================================================================
# MEILISEARCH INITIALIZATION
# =============================================================================


class MeilisearchSetupError(Exception):
    """Raised when Meilisearch connection setup fails (non-retryable)."""
    pass


# Track connection health
_last_health_check: float = 0
_health_check_interval: float = 30  # seconds


def meilisearch_headers() -> Optional[Dict[str, str]]:
    """The extra headers of the Meilisearch clients: uncompressed replies when Meilisearch
    is on this host (every shipped setup), where gzipping a search's reply (1-4 MB) costs
    more than sending it; none for a remote one, where compression saves the transfer."""
    host = urlsplit(MEILISEARCH_URL).hostname or ""
    try:
        loopback = ipaddress.ip_address(host).is_loopback
    except ValueError:
        loopback = host.lower() == "localhost"
    return {"Accept-Encoding": "identity"} if loopback else None


def init_meilisearch() -> bool:
    """Initialize Meilisearch client with timeout configuration."""
    global meili_client, meili_index, meili_search_client, _last_health_check
    try:
        # Create clients with timeout
        meili_client = meilisearch.Client(
            MEILISEARCH_URL,
            MEILISEARCH_API_KEY,
            timeout=MEILI_TIMEOUT,
            custom_headers=meilisearch_headers(),
        )
        meili_search_client = meilisearch.Client(
            MEILISEARCH_URL,
            MEILISEARCH_API_KEY,
            timeout=MEILI_TIMEOUT,
            custom_headers=meilisearch_headers(),
        )
        meili_index = meili_client.index(INDEX_NAME)

        health = meili_client.health()
        if health.get('status') != 'available':
            raise Exception(f"Meilisearch not available: {health}")

        # Test connection. The count comes from the index's stats (a search's
        # estimatedTotalHits stops at maxTotalHits, 1,000, since Meilisearch v1.59), read
        # through an index object of its own: a GET on meili_index would drop the
        # Content-Type of the headers the searches share (see health_check)
        try:
            doc_count = getattr(meili_client.index(INDEX_NAME).get_stats(), 'number_of_documents', 0)
            logger.info(f"Meilisearch connected: {doc_count:,} documents indexed (timeout={MEILI_TIMEOUT}s)")
        except Exception as e:
            logger.warning(f"Could not get document count: {e}")

        _last_health_check = time.time()
        return True
    except Exception as e:
        logger.error(f"Failed to connect to Meilisearch: {e}")
        return False


def ensure_meilisearch_connection() -> bool:
    """Check and restore Meilisearch connection if needed."""
    global meili_client, meili_index, _last_health_check

    # Quick check if client exists
    if not meili_client or not meili_index:
        logger.warning("Meilisearch client not initialized, attempting reconnection")
        return init_meilisearch()

    # Periodic health check (every 30 seconds)
    now = time.time()
    if now - _last_health_check > _health_check_interval:
        try:
            health = meili_client.health()
            if health.get('status') == 'available':
                _last_health_check = now
                return True
            else:
                logger.warning(f"Meilisearch health check failed: {health}")
                return init_meilisearch()
        except Exception as e:
            logger.warning(f"Meilisearch health check failed: {e}, attempting reconnection")
            return init_meilisearch()

    return True


def _is_retryable_error(e: Exception) -> bool:
    """Determine if an error is transient and worth retrying."""
    # Check meilisearch-specific exception types first
    error_type = type(e).__name__
    if error_type in ('MeilisearchCommunicationError', 'MeilisearchTimeoutError'):
        return True

    # Don't retry setup failures (ensure_meilisearch_connection already tried)
    if error_type == 'MeilisearchSetupError':
        return False

    # Don't retry API errors (bad queries, auth issues, etc.)
    if error_type == 'MeilisearchApiError':
        return False

    # Fallback: check error message for network-related keywords
    error_msg = str(e).lower()
    return any(keyword in error_msg for keyword in [
        'connection', 'timeout', 'refused', 'reset', 'broken pipe',
        'network', 'socket', 'eof', 'closed', 'unavailable'
    ])


T = TypeVar("T")


def _with_retries(operation: str, call: Callable[[], T], retries: int) -> T:
    """Run a Meilisearch call with error handling and retry logic.

    call reads meili_index when it runs, so a retry uses the reconnected index.
    """
    last_error = None
    attempts = 0

    for attempt in range(retries + 1):
        try:
            # Ensure connection is healthy
            if not ensure_meilisearch_connection():
                raise MeilisearchSetupError("Failed to establish Meilisearch connection")

            result = call()

            # Log recovery after successful retry
            if attempt > 0:
                logger.info(f"Meilisearch {operation} recovered after {attempt} retry(ies)")

            return result

        except Exception as e:
            last_error = e
            attempts = attempt + 1
            is_retryable = _is_retryable_error(e)
            logger.warning(
                f"Meilisearch {operation} failed (attempt {attempt + 1}/{retries + 1}): {e} "
                f"[{type(e).__name__}, retryable={is_retryable}]"
            )

            if is_retryable and attempt < retries:
                # Wait briefly before retry (exponential backoff)
                time.sleep(0.5 * (attempt + 1))
                # Force reconnection for network errors
                init_meilisearch()
            else:
                break

    # All retries exhausted
    raise Exception(f"Meilisearch {operation} failed after {attempts} attempt{'s' if attempts != 1 else ''}: {last_error}")


def _connected_index() -> Any:
    """The index object, which a successful ensure_meilisearch_connection has set."""
    if meili_index is None:
        raise MeilisearchSetupError("Meilisearch index not initialized")
    return meili_index


def safe_search(query: str, params: dict, retries: int = MEILI_MAX_RETRIES) -> dict:
    """Execute a Meilisearch search with error handling and retry logic."""
    return _with_retries("search", lambda: _connected_index().search(query, params), retries)


def safe_multi_search(searches: List[Tuple[str, Dict[str, Any]]],
                      retries: int = MEILI_MAX_RETRIES) -> List[Dict[str, Any]]:
    """Several searches (query, params) in one request (/multi-search), their results in
    order, as safe_search gives each. One failing fails them all."""
    queries = [dict(params, q=query, indexUid=INDEX_NAME) for query, params in searches]

    def call() -> List[Dict[str, Any]]:
        if meili_search_client is None:
            raise MeilisearchSetupError("Meilisearch client not initialized")
        return list(meili_search_client.multi_search(queries)["results"])

    return _with_retries("search", call, retries)


def safe_get_documents(params: dict, retries: int = MEILI_MAX_RETRIES) -> Any:
    """Fetch documents (a DocumentsResults) with error handling and retry logic.

    A POST, like a search: a GET would drop the Content-Type of the headers the index
    object shares with concurrent searches (see health_check).
    """
    return _with_retries("document fetch", lambda: _connected_index().get_documents(params), retries)


def get_framework_counts() -> Dict[str, int]:
    """Get the pages of each framework with caching (TTL; empty results aren't cached,
    and a failed refresh keeps serving the last good counts)."""
    global _frameworks_cache, _frameworks_cache_time

    if _frameworks_cache and time.time() - _frameworks_cache_time < _frameworks_cache_ttl:
        return _frameworks_cache

    try:
        if not ensure_meilisearch_connection():
            logger.warning("Cannot get framework counts: Meilisearch not connected")
            return _frameworks_cache or {}

        params: Dict[str, Any] = {"facets": ["framework"], "limit": 0}
        if "chunk_index" in filterable_attributes():
            # Pages, not documents: a long page's chunks (chunk_index 1 and up) aren't counted
            # (an index built before PROCESSOR_VERSION 6 can't filter on it: its counts are documents)
            params["filter"] = "chunk_index = 0"
        results = safe_search("", params)
        counts: Dict[str, int] = results.get("facetDistribution", {}).get("framework", {})
        if counts:
            _frameworks_cache = counts
            _frameworks_cache_time = time.time()
        return counts
    except Exception as e:
        logger.error(f"Failed to get framework counts: {e}")
        return _frameworks_cache or {}


def filterable_attributes() -> List[str]:
    """The live index's filterable attributes, cached for _frameworks_cache_ttl ([] when
    they can't be read; a failed refresh keeps the last ones read, and the next read is
    FILTERABLE_RETRY_SECONDS later).

    A new server starts beside an index the previous indexer built until its rebuild is
    swapped in (UNPREFIXED_NAME_FIELD comes with PROCESSOR_VERSION 5), and a filter on an
    attribute the index can't filter fails the whole search."""
    global _filterable_cache, _filterable_cache_time, _filterable_retry_at, _filterable_failing
    now = time.time()
    if _filterable_cache is not None and now - _filterable_cache_time < _frameworks_cache_ttl:
        return _filterable_cache
    client = meili_client
    if client is None or now < _filterable_retry_at:
        return _filterable_cache or []
    try:
        # Not meili_index: a GET on the index object the searches share drops its
        # Content-Type header (see health_check)
        index = client.index(INDEX_NAME)
        settings: List[Any] = _with_retries("settings fetch", index.get_filterable_attributes, 0)
    except Exception as e:
        # Tried again after FILTERABLE_RETRY_SECONDS, not on every search
        _filterable_retry_at = now + FILTERABLE_RETRY_SECONDS
        if not _filterable_failing:
            logger.error(f"Failed to get filterable attributes (retrying every {FILTERABLE_RETRY_SECONDS:.0f} s): {e}")
        _filterable_failing = True
        return _filterable_cache or []
    _filterable_failing = False
    attributes: List[str] = []
    for setting in settings or []:
        # Meilisearch lists a setting with features as {"attributePatterns": [...], ...}
        attributes += [setting] if isinstance(setting, str) else list(setting.get("attributePatterns") or [])
    _filterable_cache, _filterable_cache_time = attributes, time.time()
    return attributes


def get_index_metadata() -> Optional[Dict]:
    """Get metadata about the last indexing run."""
    if not meili_client:
        return None

    try:
        meta_index = meili_client.index(f"{INDEX_NAME}-meta")
        doc = meta_index.get_document("index_metadata")
        # get_document returns Document object, not dict - must convert
        return dict(doc) if doc else None
    except Exception as e:
        logger.debug(f"Could not get index metadata: {e}")
        return None


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def framework_key(text: str) -> str:
    """A framework name or query word compared as letters and digits, ignoring case."""
    return re.sub(r"[\W_]", "", text.lower())


def framework_names(framework: str) -> List[str]:
    """The names a query can call a framework value by: the value, and each part of a
    nested module's or package's ('CareKit/CareKitStore': CareKit and CareKitStore;
    'swift-log/Logging': swift-log and Logging)."""
    return [framework] + (framework.split("/") if "/" in framework else [])


class FrameworkKeys(NamedTuple):
    """The framework values by the keys (framework_key) of the names they are called by:
    the value itself ('CoreData', 'CareKit/CareKitStore'), the group before its slash
    ('CareKit'), the parts after it ('CareKitStore'), and every name (framework_names)."""
    values: Dict[str, List[str]]
    groups: Dict[str, List[str]]
    parts: Dict[str, List[str]]
    names: Dict[str, List[str]]


# The keys of the frameworks in one get_framework_counts() result (built once per result)
_framework_keys_cache: Optional[Tuple[Dict[str, int], FrameworkKeys]] = None


def framework_keys() -> FrameworkKeys:
    """The FrameworkKeys of the frameworks in the index (get_framework_counts)."""
    global _framework_keys_cache
    counts = get_framework_counts()
    if _framework_keys_cache is not None and _framework_keys_cache[0] is counts:
        return _framework_keys_cache[1]
    keys = FrameworkKeys({}, {}, {}, {})

    def add(table: Dict[str, List[str]], text: str, value: str) -> None:
        key = framework_key(text)
        if key and value not in table.setdefault(key, []):
            table[key].append(value)

    for value in counts:
        add(keys.values, value, value)
        if "/" in value:
            group, *parts = value.split("/")
            add(keys.groups, group, value)
            for part in parts:
                add(keys.parts, part, value)
        for name in framework_names(value):
            add(keys.names, name, value)
    _framework_keys_cache = (counts, keys)
    return keys


def framework_values(framework: str) -> List[str]:
    """The framework values a framework parameter names (letters and digits compared, ignoring
    case): the values it is, and every 'group/…' value when it is a group ('CareKit', 'Swift-Org', 'mlx-swift'); else the values with a part after the slash
    that it is ('CareKitUI'); else itself, which no page has. An exact value wins, unlike a
    query's names (named_frameworks): framework='MLX' is only MLX, not also 'mlx-swift/MLX'."""
    key = framework_key(framework)
    keys = framework_keys()
    found = list(dict.fromkeys(keys.values.get(key, []) + keys.groups.get(key, [])))
    return found or keys.parts.get(key) or [framework]


def framework_param_filter(framework: str) -> str:
    """The filter for the pages of the framework a framework parameter names."""
    values = framework_values(framework)
    return f'framework = "{escape_filter_value(values[0])}"' if len(values) == 1 else framework_filter(values)[0]


def framework_param_label(framework: str) -> str:
    """The framework a framework parameter was given as, with the values it names when they
    are others ('CareKit (CareKit/CareKitStore, CareKit/CareKitUI)')."""
    values = framework_values(framework)
    if len(values) == 1 and values[0].lower() == framework.lower():
        return framework
    shown = ", ".join(values[:AMBIGUITY_FRAMEWORKS_SHOWN])
    more = f" and {len(values) - AMBIGUITY_FRAMEWORKS_SHOWN} more" if len(values) > AMBIGUITY_FRAMEWORKS_SHOWN else ""
    return f"{framework} ({shown}{more})"


def unknown_framework(framework: str) -> str:
    names = {name.lower(): name for name in get_framework_counts()} if framework else {}
    if not names or any(value.lower() in names for value in framework_values(framework)):
        return ""
    close = difflib.get_close_matches(framework.lower(), list(names), n=FRAMEWORK_SUGGESTIONS)
    return (f"'{framework}' is not a framework in the index"
            + (f": did you mean {', '.join(repr(names[name]) for name in close)}?" if close else ""))


def without_framework_words(query: str, framework: str) -> str:
    """query without the words that name framework (framework_names), in one word or
    several ('SwiftUI' for SwiftUI, 'Core Data' for CoreData, 'App Intents' for AppIntents,
    'CareKit' for CareKit/CareKitStore; letters and digits compared, ignoring case), or all
    of it when nothing else is left."""
    for name in framework_names(framework):
        query = _without_name_words(query, framework_key(name))
    return query


def _without_name_words(query: str, name_key: str) -> str:
    """query without the runs of words whose keys join into name_key, or all of it when
    nothing else is left."""
    words = query.split()
    keys = [framework_key(word) for word in words]
    kept: List[str] = []
    start = 0
    while start < len(words):
        joined, end = "", 0
        for i in range(start, len(words)):
            joined += keys[i]
            if not keys[i] or not name_key.startswith(joined):
                break
            if joined == name_key:
                end = i + 1
                break
        if end:
            start = end
        else:
            kept.append(words[start])
            start += 1
    return " ".join(kept or words)


# The most words a framework's name is typed in ('Core Data', 'App Intents',
# 'Swift Argument Parser' for swift-argument-parser)
FRAMEWORK_NAME_MAX_WORDS = 4
# Words that, after a framework's name, still ask for the framework ('Vision framework',
# 'SwiftUI overview', 'Network docs'): its module page joins the results (NamedPages.join_module)
MODULE_DESCRIPTOR_WORDS = ("framework", "frameworks", "overview", "documentation", "docs", "api", "apis")
# The relevance of a module page joined for a query that is the framework's name alone (a
# full score, as a title that is the name), and for one with a descriptor word as well: just
# below, so a page titled exactly as typed ('Accessibility API') stays first
MODULE_RELEVANCE = round((1 - TITLE_BOOST_MAX) + TITLE_EXACT_BOOST, 6)
MODULE_DESCRIBED_RELEVANCE = round(MODULE_RELEVANCE - 0.001, 6)


def named_frameworks(query: str) -> Tuple[str, List[str]]:
    """The frameworks a query of several words names, and the rest of it: a run of one to
    FRAMEWORK_NAME_MAX_WORDS words that spells a framework value or one of its names
    (framework_names, compared as framework_key; the longest run from each word), every
    framework of that name ('CareKit OCKTask' -> ('OCKTask', ['CareKit/CareKitStore',
    'CareKit/CareKitUI', …]), 'WidgetKit timeline provider' -> ('timeline provider',
    ['WidgetKit'])). The query and no frameworks when it is one word, names none, or
    holds nothing else."""
    words = query.split()
    if len(words) < 2:
        return query, []
    names = framework_keys().names
    keys = [framework_key(word) for word in words]
    kept: List[str] = []
    named: List[str] = []
    start = 0
    while start < len(words):
        joined, end = "", 0
        for i in range(start, min(len(words), start + FRAMEWORK_NAME_MAX_WORDS)):
            if not keys[i]:
                break
            joined += keys[i]
            if joined in names:
                end = i + 1
        if end:
            named += names["".join(keys[start:end])]
            start = end
        else:
            kept.append(words[start])
            start += 1
    if not kept:
        return query, []
    return " ".join(kept), sorted(set(named))


def strip_sigils(text: str) -> str:
    """text without the '@' or '#' starting its words ('@State' -> 'State', '#Preview' ->
    'Preview'): SIGIL_RE."""
    return SIGIL_RE.sub("", text)


def sigil_kinds(text: str) -> Tuple[str, ...]:
    """The kinds a name text writes with '@' or '#' can be: ATTRIBUTE_KINDS for '@Name',
    MACRO_KINDS for '#Name' only, () without either (SIGIL_RE)."""
    sigils = {match.group(0) for match in SIGIL_RE.finditer(text)}
    return ATTRIBUTE_KINDS if "@" in sigils else MACRO_KINDS if sigils else ()


def kinds_filter(kinds: Tuple[str, ...]) -> str:
    """The filter for pages of these kinds."""
    return "kind IN [" + ", ".join(f'"{kind}"' for kind in kinds) + "]"


def title_boost(title: str, name: str, kind: str = "", sigil: Tuple[str, ...] = ()) -> float:
    """The boost for a page whose title is name: case and all (any case when name is all
    lowercase), ignoring case, or a function of that name (name(...)).

    sigil: the kinds the query's name can be when it wrote it '@Name' or '#Name'
    (sigil_kinds): no other symbol gets a boost (a page that is no symbol still can),
    and a macro titled 'Name(…)' is that name ('@Model' is SwiftData's Model())."""
    if sigil:
        if kind not in sigil + NON_SYMBOL_KINDS:
            return 0.0
        if kind == "macro" and title.lower().startswith(name.lower() + "("):
            return TITLE_EXACT_BOOST if title.startswith(name + "(") else TITLE_NOCASE_BOOST
    if title == name or (name.islower() and title.lower() == name):
        return TITLE_EXACT_BOOST
    if title.startswith(name + "(") and name[:1].islower() and not name.islower():
        return TITLE_EXACT_BOOST
    if title.lower() == name.lower():
        return TITLE_NOCASE_BOOST
    if title.lower().startswith(name.lower() + "("):
        return TITLE_FUNCTION_BOOST
    return 0.0


def is_landing_page(hit: Dict) -> bool:
    folder, _, name = str(hit.get("file_path", "")).lower().rpartition("/")
    return name in ("index.md", folder.rpartition("/")[2] + ".md")


def quoted_title(hit: Dict, query: str) -> bool:
    title = re.findall(r"\w+", str(hit.get("title", "")).lower())
    return (hit.get("kind") in NON_SYMBOL_KINDS and not is_landing_page(hit)
            and len(content_words(" ".join(title))) >= QUOTED_TITLE_WORDS_MIN
            and f" {' '.join(title)} " in f" {' '.join(re.findall(r'\w+', query.lower()))} ")


def named_symbol_boost(hit: Dict, words: List[str], typed: str = "") -> float:
    """NAMED_SYMBOL_BOOST for a symbol page (not an article, API collection or sample code,
    NON_SYMBOL_KINDS) whose api_name is one of several query words, a word with a capital
    letter, case and all; else 0. A word is also compared without the punctuation around it
    (NAME_EDGE_CHARS: '~Copyable', 'Sendable,', '(View)').

    typed is the query as typed, sigils kept. When it reads as a sentence (another of its
    words starts in lower case), the capital of its first word may only start it ("Color
    picker in SwiftUI", "Error handling Swift"): that word names a symbol only with another
    capital after its first letter ("NavigationView navigationBarTitle"). "Button SwiftUI"
    is no sentence, and a first word written '@Name' or '#Name' is no sentence's start
    ("#Preview macro").

    A product's name names no symbol (the hit's '_proper': NamedPages.join_identifiers)."""
    if hit.get("_proper"):
        return 0.0
    name = str(hit.get("api_name", ""))
    if (len(words) > 1 and hit.get("kind") not in NON_SYMBOL_KINDS and name != name.lower()
            and (name in words or name in [word.strip(NAME_EDGE_CHARS) for word in words])):
        typed_words = typed.split()
        if (typed_words and not SIGIL_RE.match(typed_words[0]) and name == typed_words[0].rstrip("?!.,:;")
                and name[1:] == name[1:].lower()
                and any(strip_sigils(word)[:1].islower() for word in typed_words[1:]
                        if word.rstrip(".") not in COMPARISON_WORDS)):
            return 0.0
        return NAMED_SYMBOL_BOOST
    return 0.0


PLATFORM_NAMES = frozenset(spelled for name in PLATFORMS for spelled in (name.lower(), name.lower().replace(" ", "")))


def is_platform_name(hit: Dict) -> bool:
    """Whether a page's api_name is a platform's name (PLATFORMS: the 'watchOS' and 'macOS'
    pages): a query that names a platform asks for the platform, which is no page's name."""
    return str(hit.get("api_name", "")).lower() in PLATFORM_NAMES


def deprecation_matches(deprecation: str, query: str) -> bool:
    """Whether a deprecation summary holds every word of query, each as the start of one of
    its words (as Meilisearch matches 'notification' in 'notifications'), in the text it
    shows: a link's destination ("(./view/alert%28…%29.md)") isn't read."""
    words = re.findall(r"\w+", query.lower())
    if not deprecation or not words:
        return False
    shown = re.findall(r"\w+", re.sub(r"\]\([^)]*\)", "]", deprecation).lower())
    return all(any(word.startswith(query_word) for word in shown) for query_word in words)


def calculate_relevance_score(hit: Dict, query: str, asked: str = "") -> float:
    """A search hit's relevance (0.0-1.0): Meilisearch's _rankingScore (from its ranking
    rules: matched words, typos, proximity, attribute, position, exactness), plus a
    boost when the page's title is the name asked for, or a smaller one when the page is
    the symbol one word of a longer query names (named_symbol_boost), which then scores as
    a full match for that name (a platform's name excepted: is_platform_name).

    The query may also name the page's framework ("Button SwiftUI", "Core Data
    NSPersistentContainer"): the title is compared with the rest of it. asked is the query
    as asked: a question is searched without its question words (question_terms), and a
    page titled with the question itself ("What Is Core ML Tools?") keeps its boost.

    A deprecated page the query doesn't name (no boost) ranks lower when its deprecation
    summary holds the query's words (deprecation_matches): DEPRECATED_RANKING_FACTOR.

    Names are compared without a leading '@' or '#' ('@State'), and then only a page of
    the kinds such a name can be, or one that is no symbol, is named (sigil_kinds,
    title_boost). A member the query names after its type ('Product.purchase': the hit's
    '_dotted', NamedPages) is boosted as a title that is the name but for case when that
    is the whole query, else as a named symbol. A multi-word query that names no page
    gives the pages whose title holds most of its words a small boost (title_words_boost; not
    a deprecated page).
    A page whose file is named by the query (FILE_NAME_QUERY_RE) is boosted as a title that is
    the name.
    """
    ranking = float(hit.get("_rankingScore") or 0.0)
    title = str(hit.get("title", ""))
    kind = str(hit.get("kind", ""))
    sigil = sigil_kinds(query)
    rest = strip_sigils(without_framework_words(query, str(hit.get("framework", ""))))
    boost = title_boost(title, rest, kind, sigil)
    if asked.strip():
        boost = max(boost, title_boost(title.rstrip("?"), strip_sigils(asked.strip().rstrip("?")), kind, sigil))
    # A symbol the query names by a word or a member's name, not by its title (named_symbol_boost,
    # '_dotted' 'part'): a page of the kinds a sigil name can be, when the query has one
    named = not boost and not (sigil and kind not in sigil)
    if hit.get("_dotted"):
        boost = max(boost, TITLE_NOCASE_BOOST if hit["_dotted"] == "whole" else NAMED_SYMBOL_BOOST)
    named = named and hit.get("_dotted") == "part"
    file_name = (asked.strip() or query.strip()).lower()
    if (FILE_NAME_QUERY_RE.fullmatch(file_name)
            and str(hit.get("file_path", "")).lower().rsplit("/", 1)[-1] == file_name + ".md"):
        boost = max(boost, TITLE_EXACT_BOOST)
    if not boost and not (sigil and kind not in sigil):
        boost = named_symbol_boost(hit, rest.split(), asked.strip() or query)
        if not boost and quoted_title(hit, without_framework_words(asked.strip() or query, str(hit.get("framework", "")))):
            boost = NAMED_SYMBOL_BOOST
        named = boost > 0
    if not boost and deprecation_matches(str(hit.get("deprecation") or ""), query):
        ranking *= DEPRECATED_RANKING_FACTOR
    if not boost and len(query.split()) > 1:
        boost = title_words_boost(hit, rest, len(content_words(strip_sigils(query))) - len(content_words(rest)))
    # Rounded, so that hits Meilisearch ranks alike compare equal (see rank_hits)
    relevance = round(ranking * (1 - TITLE_BOOST_MAX) + boost, 6)
    if named and not is_platform_name(hit):
        # The page is a full match for the name it is named by: its _rankingScore comes from
        # every word of the query, of which the name is one (about 1/n of them), so it only
        # orders the pages the query names among themselves
        relevance = max(relevance, round((1 - TITLE_BOOST_MAX) + NAMED_SYMBOL_BOOST * float(hit.get("_rankingScore") or 0.0), 6))
    return relevance


def title_word_match(query_word: str, title_word: str) -> bool:
    """Whether a query word is a title's word, or the same but for a short ending
    (TITLE_WORD_ENDING letters: bar/bars, request/requesting, notification/notifications),
    the shorter one of at least TITLE_WORD_MIN letters: shorter words (the 's' of "user's",
    'ML', 'to') match the titles of too many unrelated pages (measured: a how-to question's
    page fell behind one titled "…a user's location history"). A number, a version's among
    them, only matches itself: 10.1 isn't 10.15."""
    if query_word[:1].isdigit():
        return query_word == title_word
    short, long = sorted((query_word, title_word), key=len)
    return len(short) >= TITLE_WORD_MIN and long.startswith(short) and len(long) - len(short) <= TITLE_WORD_ENDING


def content_words(text: str) -> List[str]:
    """The words of text, lowercased, a version's number as one ('26.2'), QUESTION_STOP_WORDS
    left out."""
    return [word for word in re.findall(r"\d+(?:\.\d+)+|\w+", text.lower()) if word not in QUESTION_STOP_WORDS]


def camel_pieces(name: str) -> str:
    return re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name))


def name_words(title: str) -> List[str]:
    """The words of a title, lowercased, its CamelCase names split ('TimelineProvider' holds
    'timeline' and 'provider'), also after an acronym ('UIDocumentPicker' holds 'ui',
    'document' and 'picker', not 'uidocument'), a version's number as one ('26.2')."""
    return re.findall(r"\d+(?:\.\d+)+|[a-z0-9_]+", camel_pieces(title).lower())


def title_words_share(title: str, query: str, named: int = 0, symbol: bool = False) -> float:
    """The share of a query's words (content_words; 0 for fewer than two) that title holds
    (title_word_match), as a part of a name (name_words) or, unless the title is a symbol's
    name, whole ('iOS', 'SwiftData', '26.2'). A version counts as one word when title holds
    it, else as each of its numbers: 'tls10' answers less than half of 'TLS 1.3'.

    named: how many words, besides query's, name the page's framework. The page holds those
    as well, once its title holds another of the words: 'present a sheet in SwiftUI' asks
    three things, and SwiftUI's sheet answers two, as a StoreKit page titled with 'present'
    and 'sheet' does."""
    words = content_words(query)
    if len(words) + named < 2:
        return 0.0
    title_words = name_words(title) + ([] if symbol else content_words(title))
    held = sum(any(title_word_match(word, title_word) for title_word in title_words) for word in words)
    lacked = sum(word.count(".") for word in words if word not in title_words)
    return (held + named) / (len(words) + lacked + named) if held else 0.0


def title_words_boost(hit: Dict, query: str, named: int = 0) -> float:
    """TITLE_WORDS_BOOST times the share of query's words the hit's title holds
    (title_words_share, with named), when that is at least TITLE_WORDS_MIN_SHARE; a symbol's
    title is its api_name ('requestWhenInUseAuthorization', not its argument labels), else 0.

    A symbol whose name lacks some of the words gets it times the share of the name's own
    words the query holds: each further word of a name makes it another thing
    ('presentMultiSeatDataSharingConsentSheet' isn't 'present a sheet', 'sheet' is). An
    article's title is a sentence, and a name holding every word of the query is an answer
    whatever else it says ('DefaultStringInterpolation' for 'string interpolation').

    A deprecated page gets none: this boost is for a page the query describes, not names,
    and a query describing a task ("schedule a local notification") is answered by the
    current API, which the deprecated page's summary points to. One the query names keeps
    its title boost ('UILocalNotification')."""
    if hit.get("deprecated"):
        return 0.0
    kind = str(hit.get("kind", ""))
    title = str(hit.get("title", ""))
    name = title if kind in NON_SYMBOL_KINDS else str(hit.get("api_name") or title)
    share = title_words_share(name, query, named, symbol=kind not in NON_SYMBOL_KINDS)
    if share < TITLE_WORDS_MIN_SHARE:
        return 0.0
    if share < 1 and kind not in NON_SYMBOL_KINDS:
        asked = content_words(query)
        own = [word for word in name_words(name) if word not in QUESTION_STOP_WORDS]
        share *= sum(any(title_word_match(word, other) for other in asked) for word in own) / max(1, len(own))
    return TITLE_WORDS_BOOST * share


def spelled_name(query: str) -> str:
    """The name a query of two or more words spells, its words joined ('vision entitlement
    services' -> 'visionentitlementservices'), when each word is letters, digits or '_';
    else ''."""
    words = query.split()
    if len(words) > 1 and all(re.fullmatch(r"\w+", word) for word in words):
        return "".join(words)
    return ""


def spells_title(title: str, spelled: str) -> bool:
    """Whether title is a type's or framework's name (a capital first, no whitespace) that
    spelled is, ignoring case. A member's name (lowerCamelCase) is left out: members are
    named with everyday phrases ('table view' would spell the tableView properties and
    tableView(...) methods of hundreds of types)."""
    return title[:1].isupper() and not re.search(r"\s", title) and title.lower() == spelled.lower()


def titled_with(title: str, name: str) -> bool:
    """Whether title is a type's name (a capital first, as for spells_title: a member's
    lowerCamelCase name is left out) that name is, ignoring case, its words also in the
    singular and joined: HIG's "Buttons", "Tab views" and "Text fields" are the pages for
    Button, TabView and TextField."""
    return bool(name) and title[:1].isupper() and "".join(singular_word(word) for word in title.split()).lower() == name.lower()


def is_identifier(word: str) -> bool:
    """Whether a word is plainly an identifier, one a developer typed as a name: letters, digits
    and '_' with a capital after its first character and a lower case letter somewhere
    ('NavigationView', 'layoutSubviews', 'UITableView'; not 'Button', 'URL' or 'view')."""
    return (len(word) >= 2 and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", word) is not None
            and re.search(r"[A-Z]", word[1:]) is not None and re.search(r"[a-z]", word) is not None)


def spelled_relevance(hit: Dict) -> float:
    """The relevance of a page whose name a query's words spell: as for a title that is the
    name but for case (TITLE_NOCASE_BOOST), from the _rankingScore of the name's own search
    (1.0 for its exact title). So it ranks after a page titled with the query itself ('text
    field': AppKit's "Text Field", then SwiftUI's TextField) and above every other page."""
    return round(float(hit.get("_rankingScore") or 0.0) * (1 - TITLE_BOOST_MAX) + TITLE_NOCASE_BOOST, 6)


def held_words(words: List[str], filters: List[str]) -> List[str]:
    if not 0 < len(words) <= RETRIED_WORDS_MAX:
        return []
    params: Dict[str, Any] = {"limit": 1, "attributesToRetrieve": ["file_path"], "showRankingScore": True}
    if filters:
        params["filter"] = " AND ".join(filters)
    found = safe_multi_search([(f"{word} ", params) for word in words])
    return [word for word, result in zip(words, found) if best_ranking(result.get("hits", [])) >= HELD_WORD_RANKING]


def search_words(query: str) -> List[str]:
    return [word for word in {word.lower(): word for word in query.split()}.values()
            if word.lower() not in QUESTION_STOP_WORDS]


def words_the_docs_hold(query: str, hits: List[Dict[str, Any]], filters: List[str]) -> Tuple[List[str], List[str]]:
    words = search_words(query)
    if not 1 < len(words) <= RETRIED_WORDS_MAX or (hits and best_ranking(hits) >= PART_MATCHED_RANKING):
        return [], []
    frameworks = framework_keys().names
    named = [word for word in words if frameworks.get(framework_key(word))]
    held = held_words([word for word in words if word not in named], filters)
    unmatched = [word for word in words if word not in named and word not in held]
    return ([word for word in words if word not in unmatched], unmatched) if held and unmatched else ([], [])


def best_ranking(hits: List[Dict[str, Any]]) -> float:
    return max((float(hit.get("_rankingScore") or 0.0) for hit in hits), default=0.0)


def longest_known_start(name: str, filters: List[str]) -> str:
    pieces = camel_pieces(name).split()
    starts = ["".join(pieces[:count]) for count in range(len(pieces) - 1, 1, -1)]
    if not starts or filter_value_bytes(name) > MAX_FILTER_VALUE_BYTES:
        return ""
    values = ", ".join(f'"{escape_filter_value(start, max_length=None)}"' for start in starts)
    params = {"limit": SYMBOL_CANDIDATES, "attributesToRetrieve": ["api_name"],
              "filter": " AND ".join([*filters, f"api_name IN [{values}]"])}
    known = {hit.get("api_name") for hit in safe_search("", params).get("hits", [])}
    return next((start for start in starts if start in known), "")


def name_parts(query: str, filters: List[str]) -> Tuple[List[str], List[str]]:
    words = search_words(query)
    if len(words) > RETRIED_WORDS_MAX:
        return [], []
    start = longest_known_start(words[0], filters) if len(words) == 1 else ""
    if start:
        return [start], words
    parts = held_words([part for part in dict.fromkeys(name_words(" ".join(words)))
                        if len(part) >= NAME_PART_MIN], filters)
    return (parts, words) if len(parts) > 1 else ([], [])


def question_terms(original_query: str, query: str) -> str:
    """The words to search for: query without QUESTION_STOP_WORDS when original_query is a
    question (all of query when every word is one), and without the COMPARISON_WORDS of a
    comparison; else query unchanged. A selector or key path is its name (SELECTOR_RE).

    A question ends with "?", or starts with one of QUESTION_START_WORDS and has another of
    QUESTION_STOP_WORDS ("how do I present a sheet"); a title like "What’s New" is not one.
    """
    def plain(word: str) -> str:
        return re.sub(r"[^\w']", "", word.lower().replace("\u2019", "'"))

    selector = SELECTOR_RE.fullmatch(query)
    if selector:
        original_query = query = selector.group(1)
    words = query.split()
    original_words = [plain(word) for word in original_query.split()]
    is_question = original_query.rstrip().endswith("?") or (
        bool(original_words) and original_words[0] in QUESTION_START_WORDS
        and any(word in QUESTION_STOP_WORDS for word in original_words[1:]))
    if len(words) >= 2 and is_question:
        query = " ".join(w for w in words if plain(w) not in QUESTION_STOP_WORDS) or query
    words = query.split()
    kept = [w for w in words if w.rstrip(".") not in COMPARISON_WORDS]
    return " ".join(kept) if len(kept) >= 2 and len(kept) < len(words) else query


def wildcard_prefix(pattern: str) -> str:
    """A wildcard pattern's literal text before its first '*' or '?'."""
    return re.split(r'[*?]', pattern)[0].strip()


def wildcard_matches(hits: List[Dict], pattern: "re.Pattern[str]", same_case: "re.Pattern[str]",
                     literal_chars: int) -> List[Dict]:
    """The hits whose title or api_name the wildcard pattern matches ignoring case (pattern
    is lowercased), each with its '_relevance', how closely the name fits the pattern: the
    share of the name the pattern's literal characters make up, ignoring case (UIView*
    gives UIView 1.0 and UIViewController 0.375), and its '_case_rank': 0 for a name in the
    pattern's own case (same_case matches it), 1 for any other, which rank_hits puts after
    the names in the pattern's case ('UI*' lists UIKey before uid; a pattern all in lower
    case matches every case, see search_apple_docs). The case orders the matches but leaves
    their relevance alone, so 'nsview*' shows NSView at 100% as 'NSView*' does, and
    relevance_threshold keeps it."""
    matches = []
    for hit in hits:
        for field in ("title", "api_name"):
            name = str(hit.get(field, ""))
            if pattern.match(name.lower()):
                hit['_relevance'] = round(min(1.0, literal_chars / max(1, len(name))), 6)
                hit['_case_rank'] = 0 if same_case.match(name) else 1
                matches.append(hit)
                break
    return matches


def list_names_by_prefix(prefix: str, filters: List[str]) -> Tuple[List[Dict[str, Any]], int]:
    """The pages whose api_name starts with prefix (ignoring case), within the filters: at
    most WILDCARD_NAME_LIMIT of their documents (file_path, title, api_name, platforms,
    importance and whether a package's copy, for rank_hits), and how many documents there are."""
    params = {
        "filter": " AND ".join(filters + [f'api_name STARTS WITH "{escape_filter_value(prefix)}"']),
        "fields": ["file_path", "title", "api_name", "platforms", IMPORTANCE_FIELD, INHERITED_FIELD],
        "limit": WILDCARD_NAME_LIMIT,
    }
    results = safe_get_documents(params)
    return [dict(doc) for doc in results.results], int(results.total)


def fetch_hits_by_path(paths: List[str], filters: List[str], attrs: List[str]) -> Dict[str, Dict[str, Any]]:
    """One search hit (attrs) per page of these paths, by file_path."""
    values = ", ".join(f'"{escape_filter_value(path, max_length=None)}"' for path in paths)
    params = {
        "limit": len(paths),
        "attributesToRetrieve": attrs,
        "distinct": "file_path",
        "filter": " AND ".join(filters + [f"file_path IN [{values}]"]),
    }
    return {str(hit.get("file_path")): hit for hit in safe_search("", params).get("hits", [])}


def api_name_filter(name: str) -> str:
    """The filter for the pages whose api_name is name (ignoring case, as filters compare)."""
    return f'api_name = "{escape_filter_value(name, max_length=None)}"'


# The fields of a symbol lookup's candidates (symbol_candidates)
SYMBOL_FIELDS = ["title", "framework", "kind", "url", "file_path", "api_name", "platforms", IMPORTANCE_FIELD]


def called_pages(call: Tuple[str, str, List[str]], filters: List[str]) -> List[Dict[str, Any]]:
    """The pages a call names ('View.onChange(of:)', 'UIImage(systemName:)', 'onChange(of:)'),
    in the order search_apple_docs lists them."""
    def search(words: str, within: List[str]) -> List[Dict[str, Any]]:
        params = {"limit": SYMBOL_CANDIDATES, "attributesToRetrieve": [*SYMBOL_FIELDS, "deprecated", INHERITED_FIELD],
                  "distinct": "file_path", "filter": " AND ".join(within)}
        return list(safe_search(words, params).get("hits", []))

    pages = call_pages(call, filters, search)[1] or bare_call_pages(call, filters, search)
    return rank_hits([dict(page, _relevance=page["_call"]) for page in pages])


def symbol_candidates(name: str, framework: str = "",
                      kinds_filter: str = TYPE_KINDS_FILTER) -> Tuple[List[Dict[str, Any]], List[str]]:
    """The pages expand_result's symbol lookup chooses from, one hit per page: the types
    whose api_name is name (ignoring case; the kinds of kinds_filter), the other pages named
    so, then the top matches for name (SYMBOL_CANDIDATES of each), within framework when
    given. Also, without a framework, every framework that has a page whose api_name is
    name (its pages can outnumber the candidates: 'init' names ~24,000)."""
    base = [framework_param_filter(framework)] if framework else []
    named = api_name_filter(name)
    searches = [base + [named, kinds_filter], base + [named], base]
    candidates: List[Dict[str, Any]] = []
    frameworks: List[str] = []
    seen = set()
    queries: List[Tuple[str, Dict[str, Any]]] = []
    for filters in searches:
        params: Dict[str, Any] = {
            "limit": SYMBOL_CANDIDATES,
            "attributesToRetrieve": SYMBOL_FIELDS,
            # One candidate per page, so the chunks of one long page can't fill the window
            "distinct": "file_path",
        }
        if filters:
            params["filter"] = " AND ".join(filters)
        if filters == [named]:
            # Without a framework: every framework that has a page of that name, for the note
            params["facets"] = ["framework"]
        queries.append((name, params))
    # The searches need only the name: one request
    for (_, params), results in zip(queries, safe_multi_search(queries)):
        if "facets" in params:
            frameworks = sorted(results.get("facetDistribution", {}).get("framework", {}))
        for hit in results.get("hits", []):
            if hit.get("file_path") not in seen:
                seen.add(hit.get("file_path"))
                candidates.append(hit)
    return candidates, frameworks


def symbols_missing(query: str, hits: List[Dict[str, Any]]) -> List[str]:
    words = [re.match(r"[@#]?\w*", word.strip(NAME_EDGE_CHARS)) for word in query.split()]
    typed = {strip_sigils(word.group()): word.group() for word in words if word}
    held = {str(hit.get("_unprefixed") or hit.get("api_name", "")).lower() for hit in hits}
    held.update(word for hit in hits for word in re.findall(r"\w+", str(hit.get("title", "")).lower()))
    frameworks = framework_keys().names
    return [word for name, word in typed.items() if is_identifier(name) and (len(words) == 1 or name[0].isupper())
            and name.lower() not in held and name.lower() not in PLATFORM_NAMES and not frameworks.get(framework_key(name))]


def symbols_elsewhere(names: List[str], framework: str) -> List[str]:
    notes = []
    for typed in names[:NAMED_PAGES_MAX] if not unknown_framework(framework) else []:
        name, sigil = strip_sigils(typed), sigil_kinds(typed)
        candidates, frameworks = symbol_candidates(name, kinds_filter=kinds_filter(sigil) if sigil else TYPE_KINDS_FILTER)
        page = pick_symbol(candidates, name, sigil)
        if (page and page.get("api_name") == name != "init" and page.get("kind") not in NON_SYMBOL_KINDS
                and not set(frameworks) & set(framework_values(framework))):
            notes.append(f"{framework} has no page named '{typed}', {page.get('framework')} has "
                         f"(-> expand_result: {page.get('file_path')})")
    return notes


def generality(hit: Dict[str, Any]) -> Tuple[int, int, int]:
    """A sort key for pages that otherwise tie, the more general first: the shallower path
    within its framework, then the shorter (a type before its members, a base class's
    method before a subclass's override; Foundation Models' LanguageModelSession before
    the Python SDK's api/session), then the page available on more platforms
    (Foundation's UserDefaults before TVMLKit JS's, UIKit's viewDidLoad() before
    AppKit's). The whole path would favor the framework with the shorter directory name."""
    in_framework = str(hit.get("file_path", "")).split("/", 2)[-1]
    return in_framework.count("/"), len(in_framework), -len(hit.get("platforms") or [])


def pick_symbol(candidates: List[Dict[str, Any]], name: str,
                sigil: Tuple[str, ...] = ()) -> Optional[Dict[str, Any]]:
    """The candidate that is name's page, or None.

    In order: an exact, case-sensitive title ('Button' over 'Button tags'), that name's
    function page ('withAnimation' -> 'withAnimation(_:_:)'), then the looser
    case-insensitive matches. Among the candidates of the first of these that has any: a
    type before a member, then the shortest title (the simplest overload), then the page
    more pages link to (importance: 'init(from:)' -> Decodable's, of 388 pages of that title;
    an overload family counts at its most linked page, so its preferred overload stays
    first), then the more general page (generality), then the candidates' order.

    sigil: the kinds name can be when it was written '@Name' or '#Name' (sigil_kinds):
    only a candidate of these can be its page, and a macro titled 'Name(…)' is the exact
    name ('@Model' -> SwiftData's Model()).
    """
    lower = name.lower()
    if sigil:
        candidates = [h for h in candidates if h.get("kind") in sigil]
    tiers: List[Callable[[Dict[str, Any]], bool]] = [
        lambda h: h.get("title", "") == name or (
            bool(sigil) and h.get("kind") == "macro" and h.get("title", "").startswith(name + "(")),
        lambda h: h.get("title", "").startswith(name + "("),
        lambda h: h.get("title", "").lower() == lower or h.get("api_name", "").lower() == lower,
        lambda h: h.get("title", "").lower().startswith(lower + "("),
        lambda h: lower in h.get("api_name", "").lower(),
    ]
    for tier in tiers:
        matches = [h for h in candidates if tier(h)]
        if matches:
            best = family_importance(matches)
            return min(matches, key=lambda h: (h.get("kind") not in TYPE_KINDS, len(h.get("title", "")),
                                               -best[overload_family(h)],
                                               *generality(h)))
    return None


def importance(hit: Dict[str, Any]) -> int:
    """How much of the docs links to a page (its IMPORTANCE_FIELD: the frameworks, then the
    pages that link to it), 0 for a page without it (an index built before the field)."""
    return int(hit.get(IMPORTANCE_FIELD) or 0)


def overload_family(hit: Dict[str, Any]) -> str:
    """The path of a page's overload family: its file_path without a disambiguation suffix
    (without_disambiguation), the path of DocC's preferred overload."""
    return without_disambiguation(str(hit.get("file_path", "")))


def family_importance(hits: List[Dict[str, Any]]) -> Dict[str, int]:
    """The importance of each overload family among hits (overload_family): that of its most
    linked page. The overloads of one symbol are one unit, not rivals: a suffixed overload
    that more pages link to must not outrank DocC's preferred one, the unsuffixed page."""
    best: Dict[str, int] = {}
    for hit in hits:
        best[overload_family(hit)] = max(best.get(overload_family(hit), 0), importance(hit))
    return best


def is_package_copy(hit: Dict[str, Any]) -> bool:
    """Whether a page is a package's copy of a symbol it inherits (a Swift Package Index or
    docs.swift.org page whose overview starts 'Inherited from `Type`'): its text is the
    original's. False for a page of an index built before the field."""
    return bool(hit.get(INHERITED_FIELD))


def tied_rank(hit: Dict[str, Any]) -> Tuple[Any, ...]:
    """What rank_hits ranks a hit by before the tie-breaks: hits with the same value tie."""
    return (hit.get('_case_rank', 0), hit['_relevance'], bool(hit.get("deprecated")),
            not hit.get("_leveled"), bool(hit.get("_after_type")))


def prefer_important(hits: List[Dict[str, Any]],
                     group: Callable[[Dict[str, Any]], Optional[Hashable]]) -> List[Dict[str, Any]]:
    """The hits (ranked), with the members of each group within a run of equally ranked hits
    (tied_rank) ordered by importance,
    the most linked first, in the slots those members held. The overloads of one symbol
    (family_importance) go together at their most linked one's importance, in their order
    (the preferred overload first, generality). group gives a hit's group, or None for none;
    hits in no group, and hits of other runs, keep their places."""
    ordered: List[Dict[str, Any]] = []
    start = 0
    while start < len(hits):
        end = start + 1
        while end < len(hits) and tied_rank(hits[end]) == tied_rank(hits[start]):
            end += 1
        run = hits[start:end]
        slots: Dict[Hashable, List[int]] = {}
        for position, hit in enumerate(run):
            name = group(hit)
            if name is not None:
                slots.setdefault(name, []).append(position)
        for positions in slots.values():
            members = [run[position] for position in positions]
            best = family_importance(members)
            first: Dict[str, int] = {}
            for number, member in enumerate(members):
                first.setdefault(overload_family(member), number)
            for position, hit in zip(positions, sorted(
                    members, key=lambda member: (-best[overload_family(member)], first[overload_family(member)]))):
                run[position] = hit
        ordered += run
        start = end
    return ordered


def rank_hits(hits: List[Dict]) -> List[Dict]:
    """Hits by relevance (their '_relevance'), best first, a wildcard match not in the
    pattern's case after those that are (its '_case_rank', wildcard_matches). Equally
    relevant hits go a deprecated page after the others (RealityKit's deprecated
    accessibilityLabel after the current ones), then a type level_types raised before the
    other pages, then a member joined for a type after it ('_after_type'), then the more
    general page first (generality), then in Meilisearch's order.

    A package's copy of an inherited symbol (is_package_copy) is left out when a page that is
    no copy has its title: 'sheet(isPresented:…)' once, not once per package that inherits
    it. A search within the package keeps its copies. Among equally ranked hits, the pages
    with one title go the most linked first (importance: Decodable's 'init(from:)' before
    the 387 others), and the types of one name (the same type in other prefixes) too
    ('view controller': UIViewController before AUViewController), as do the overloads
    joined for one type and member name. Importance only breaks ties."""
    ranked = sorted(hits, key=lambda hit: (hit.get('_case_rank', 0), -hit['_relevance'], bool(hit.get("deprecated")),
                                           not hit.get("_leveled"), bool(hit.get("_after_type")), *generality(hit)))
    originals = {hit.get("title") for hit in ranked if not is_package_copy(hit)}
    ranked = [hit for hit in ranked if not is_package_copy(hit) or hit.get("title") not in originals]
    ranked = prefer_important(ranked, lambda hit: str(hit.get("title")))
    ranked = prefer_important(ranked, lambda hit: str(hit.get("_unprefixed") or hit.get("api_name") or "").lower()
                              if hit.get("kind") in TYPE_KINDS else None)
    return prefer_important(ranked, lambda hit: (hit["_inherited_by"][0], str(hit.get("api_name", "")).lower())
                            if hit.get("_inherited_by") else None)


def member_tiers(page: Dict) -> List[List[str]]:
    """The type's own directory, then each tier of ancestors, as filter values.
    A missing or malformed field gives only the type's own directory."""
    own = str(page.get("file_path", "")).removesuffix(".md") + "/"
    tiers = [[own] if filter_value_bytes(own) <= MAX_FILTER_VALUE_BYTES else []]
    ancestors = page.get(ANCESTORS_FIELD)
    if isinstance(ancestors, list) and all(isinstance(tier, list) and all(isinstance(key, str) for key in tier)
                                           for tier in ancestors):
        for tier in ancestors:
            paths = [f"documentation/{key}/" for key in tier]
            tiers.append([path for path in paths if filter_value_bytes(path) <= MAX_FILTER_VALUE_BYTES])
    return tiers


def combined_tiers(pages: List[Dict]) -> List[List[str]]:
    """All types' own directories together, then all their first ancestors together, and so on."""
    tiers: List[List[str]] = []
    for page in pages:
        for level, paths in enumerate(member_tiers(page)):
            if level == len(tiers):
                tiers.append([])
            tiers[level].extend(paths)
    return tiers


def directory_filter(tiers: List[List[str]]) -> str:
    paths = dict.fromkeys(path for tier in tiers for path in tier)
    return " OR ".join(f'file_path STARTS WITH "{escape_filter_value(path, max_length=None)}"' for path in paths)


def nearest_members(found: List[Dict], tiers: List[List[str]], member: str) -> List[Dict]:
    """The matches in the first tier that has any. Under the type any descendant counts,
    under an ancestor only a direct child does."""
    candidates = [(hit, str(hit.get("file_path", "")).lower()) for hit in found
                  if str(hit.get("api_name", "")).lower() == member]
    for level, tier in enumerate(tiers):
        paths = tuple(path.lower() for path in tier)
        if level == 0:
            matches = [hit for hit, path in candidates if path.startswith(paths)]
        else:
            matches = [hit for hit, path in candidates if path.rpartition("/")[0] + "/" in paths]
        if matches:
            return matches
    return []


def best_directory(matches: List[Dict], cased: str) -> List[Dict]:
    """Keep one directory within a tier, even for a class with two superclasses."""
    if not matches:
        return []
    best = family_importance(matches)
    first = min(matches, key=lambda h: (h.get("api_name") != cased, -best[overload_family(h)], *generality(h)))
    directory = first["file_path"].rpartition("/")[0]
    return [hit for hit in matches if hit["file_path"].rpartition("/")[0] == directory]


def best_tier_pages(found: List[Dict], tiers: List[List[str]], member: str, cased: str) -> List[Dict]:
    """The member's pages in the best directory of the nearest matching tier."""
    return best_directory(nearest_members(found, tiers, member), cased)


class NamedMember(NamedTuple):
    """A member a query names beside its type (named_members)."""
    name: str
    labels: List[str]
    called: bool


def title_labels(hit: Dict) -> List[str]:
    """The argument labels in a page's title, in lower case, '_' for an argument without one."""
    return [label.lower() for label in re.findall(r"(\w+):", str(hit.get("title", "")))]


def in_named_framework(page: Dict, query: str, hits: List[Dict]) -> bool:
    """False for a type when the query names a framework that has another type of its name
    among the hits ("AppKit NSLayoutManager …" is not about UIKit's)."""
    frameworks = named_frameworks(query)[1]
    return page.get("framework") in frameworks or not any(
        hit.get("api_name") == page.get("api_name") and hit.get("framework") in frameworks
        and hit.get("kind") in TYPE_KINDS for hit in hits)


def named_members(page: Dict, query: str, typed: str, hits: List[Dict]) -> List[NamedMember]:
    """For a type named by a word, the members the rest of the query can name: the method of
    the first call in it ("Int64 multipliedReportingOverflow(by:) traps"), whose labels are
    the call's, then its first word, with the other words as labels. The words of a call
    without a colon ('init(systemName)') are its labels, or else its arguments; a parameter as
    declared ('from decoder: Decoder') gives its label. A type named only within the call's
    brackets isn't the call's. Beside a call the type's capital doesn't start a sentence
    (named_symbol_boost)."""
    name = str(page.get("api_name", ""))
    if page.get("kind") in NON_SYMBOL_KINDS or not name or name not in typed or is_platform_name(page):
        return []
    rest = strip_sigils(without_framework_words(query, str(page.get("framework", ""))))
    sigil = sigil_kinds(query)
    if sigil and page.get("kind") not in sigil:
        return []
    named = []
    text = FAILABLE_INIT_RE.sub("init", typed)
    call = next((call for call in CALL_IN_QUERY_RE.finditer(text) if call[1].lower() != name.lower()), None)
    if (call and name in re.findall(r"\w+", text[:call.start()] + " " + text[call.end():])
            and named_symbol_boost(page, rest.split()) > 0 and in_named_framework(page, typed, hits)):
        member, arguments = call.groups()
        readings = [call_labels(",".join(PARAMETER_TWO_NAMES_RE.sub(r"\1:", argument)
                                         for argument in split_arguments(arguments)))]
        if ":" not in arguments:
            readings.insert(0, re.findall(r"\w+", arguments))
        named += [NamedMember(member, [label.lower() for label in labels], True) for labels in readings]
    other = [word for word in re.findall(r"\w+", rest)
             if word.lower() not in QUESTION_STOP_WORDS and word.lower() != name.lower()]
    if other and named_symbol_boost(page, rest.split(), typed) > 0:
        named.append(NamedMember(other[0], [word.lower() for word in other[1:]], False))
    return named


def member_before_type(hits: List[Dict], query: str, asked: str = "") -> List[Dict]:
    """Move a member named with its type just ahead of it when the remaining words are
    labels of the member. Look under the type first, then its ancestors, nearest first.
    Within a tier prefer the name as typed, then, for a call, the type's own members to those
    of a type within it, then the labels typed; then rank order. Only a member that ranks after
    the type moves."""
    typed = asked.strip() or query
    moves = []
    for page in hits[:SYMBOL_CANDIDATES]:
        tiers = member_tiers(page)
        for named in named_members(page, query, typed, hits):
            matches = [(hit, title_labels(hit)) for hit in nearest_members(
                hits, tiers if page.get("kind") in TYPE_KINDS else tiers[:1], named.name.lower())]
            matches = [(hit, labels) for hit, labels in matches
                       if all(label in labels for label in named.labels if label != "_")
                       and (labels or not named.labels)]
            if matches:
                own = str(page.get("file_path", "")).removesuffix(".md").lower()
                moves.append((page, min(matches, key=lambda match: (
                    match[0].get("api_name") != named.name,
                    named.called and str(match[0].get("file_path", "")).lower().rpartition("/")[0] != own,
                    named.called and (match[1] != named.labels or "(" not in str(match[0].get("title", "")))))[0]))
                break
    ranked = list(hits)
    for page, member in moves:
        at = next(i for i, hit in enumerate(ranked) if hit is page)
        member_at = next(i for i, hit in enumerate(ranked) if hit is member)
        if at < member_at:
            ranked.insert(at, ranked.pop(member_at))
    return ranked


def place_named_framework(hits: List[Dict], query: str) -> List[Dict]:
    names = framework_keys().names
    types = {hit.get("api_name") for hit in hits if hit.get("kind") in TYPE_KINDS}
    words = [word for word in (word.strip(NAME_EDGE_CHARS) for word in query.split())
             if is_identifier(word) and word.lower() not in PLATFORM_NAMES and word not in types]
    asked = {value for word in words for value in names.get(framework_key(word), [])}
    last = FRAMEWORK_PLACE - 1
    if not asked or len(hits) <= last or hits[last]["_relevance"] >= 1 - TITLE_BOOST_MAX:
        return hits
    at = next((i for i, hit in enumerate(hits) if hit.get("framework") in asked), 0)
    return [*hits[:last], hits[at], *hits[last:at], *hits[at + 1:]] if at > last else hits


def parent_name(file_path: str) -> str:
    """The name of the directory a page is in, within its framework's ('product' for
    StoreKit/product/purchase(options).md), without the language and kind suffix Apple
    gives a directory when two symbols share its name ('text-swift.struct' -> 'text'); for
    a page at its framework's root, the framework's ('SwiftUI.Text' names SwiftUI/text.md)."""
    parts = file_path.split("/")
    if len(parts) < 3:
        return ""
    return KIND_DIRECTORY_SUFFIX_RE.sub("", parts[-2].lower())


def inherited_dotted_pages(token: str, hits: List[Dict], filters: List[str], params: Dict[str, Any]) -> List[Dict]:
    """On a miss for this token, look under its type and that type's ancestors.
    In 'A.B.member' only a B under A can supply the member."""
    parts = token.split(".")
    member = parts[-1]
    pages = [page for page in hits if page.get("kind") in TYPE_KINDS
             and str(page.get("api_name", "")).lower() == parts[-2].lower()
             and (len(parts) < 3 or parent_name(page["file_path"]) == parts[-3].lower())]
    starts = directory_filter(combined_tiers(pages))
    if not starts:
        return []
    flt = " AND ".join(filters + [api_name_filter(member), f"({starts})"])
    found = safe_search(member, dict(params, filter=flt, limit=SYMBOL_CANDIDATES)).get("hits", [])
    matches = [hit for page in pages for hit in best_tier_pages(found, member_tiers(page), member.lower(), member)]
    return [hit for hit in matches if hit.get("api_name") == member] or matches


def dotted_member_pages(token: str, filters: List[str], params: Dict[str, Any],
                        expand: bool = False) -> List[Dict[str, Any]]:
    """The pages a dotted name names ('Product.purchase', 'DispatchQueue.main.async'): the
    pages whose api_name is its last component and whose directory (parent_name) is one
    of the others, from the top SYMBOL_CANDIDATES matches for its components as words,
    within the filters (params: the search's other parameters). Each is scored as a page
    named after the member is (its _rankingScore from a search for that name within
    those pages), not by the type's name, which their text may not hold."""
    parts = token.split(".")
    member, parents = parts[-1], {part.lower() for part in parts[:-1]}
    # Only their paths: the pages under a parent are fetched whole by the second search
    query = " ".join(parts)
    options = {"limit": SYMBOL_CANDIDATES, "attributesToRetrieve": ["file_path"], "distinct": "file_path",
               "filter": " AND ".join(filters + [api_name_filter(member)])}
    if expand:
        candidates, types = safe_multi_search([(query, options), type_search(parts[-2], filters)])
    else:
        candidates = safe_search(query, options)
    paths = [str(hit.get("file_path", "")) for hit in candidates.get("hits", [])
             if parent_name(str(hit.get("file_path", ""))) in parents]
    paths = [path for path in paths if filter_value_bytes(path) <= MAX_FILTER_VALUE_BYTES]
    if paths:
        values = ", ".join(f'"{escape_filter_value(path, max_length=None)}"' for path in paths)
        flt = " AND ".join(filters + [f"file_path IN [{values}]"])
        members = safe_search(member, dict(params, limit=len(paths), filter=flt)).get("hits", [])
        if members:
            return list(members)
    return inherited_dotted_pages(token, types.get("hits", []), filters, params) if expand else []


def unprefixed_search(names: List[str], filters: List[str],
                      params: Dict[str, Any]) -> Optional[Tuple[str, Dict[str, Any]]]:
    """The search (query, params) for the types whose name without its prefix
    (UNPREFIXED_NAME_FIELD) is one of names, ignoring case, within the filters (at most
    SYMBOL_CANDIDATES; params: the search's other parameters), each hit with its
    UNPREFIXED_NAME_FIELD; None when there is nothing to look up."""
    names = [name for name in dict.fromkeys(names) if name]
    if not names or UNPREFIXED_NAME_FIELD not in filterable_attributes():
        # (An index built before the field: none of its types is found so)
        return None
    values = ", ".join(f'"{escape_filter_value(name, max_length=None)}"' for name in names)
    flt = " AND ".join(filters + [f"{UNPREFIXED_NAME_FIELD} IN [{values}]", TYPE_KINDS_FILTER])
    # With the name each was found by (the type's own spelling: 'ContactStore')
    attrs = list(params.get("attributesToRetrieve") or []) + [UNPREFIXED_NAME_FIELD]
    return "", dict(params, limit=SYMBOL_CANDIDATES, filter=flt, attributesToRetrieve=attrs)


def unprefixed_type_pages(names: List[str], filters: List[str], params: Dict[str, Any],
                          run: Callable[[str, Dict[str, Any]], Dict[str, Any]] = safe_search) -> List[Dict[str, Any]]:
    """The hits of unprefixed_search, run by run (a search)."""
    search = unprefixed_search(names, filters, params)
    return list(run(*search).get("hits", [])) if search else []


def singular_compound(words: List[str]) -> str:
    """The name words spell with each word before the last in the singular, as a compound
    name has them ('Contacts store' -> 'Contactstore', 'Photos library' -> 'Photolibrary'):
    a final 's' dropped from a word of more than three letters not ending in 'ss', in any
    case ('CONTACTS store'). '' for one word, or when no such word ends in 's'."""
    if len(words) < 2:
        return ""
    singular = [word[:-1] if len(word) > 3 and word.lower().endswith("s") and not word.lower().endswith("ss")
                else word for word in words[:-1]]
    return "".join(singular + words[-1:]) if singular != words[:-1] else ""


def singular_word(word: str) -> str:
    """A plural word's singular, as a type is named ('optionals' -> 'optional', 'Tips' ->
    'Tip'): -ies to -y, -ss/-x/-ch/-sh/-z plus 'es' without the 'es', else a final 's'
    dropped, in the word's case (lower case or capitalized). A word that isn't letters
    only, is in mixed case, has fewer than four letters or ends in os, ss, us or is
    ('status', 'class', 'analysis', 'macOS') is returned as it is."""
    if not re.fullmatch(r"[A-Za-z]+", word) or not (word.islower() or word[0].isupper() and word[1:].islower()):
        return word
    lower = word.lower()
    if len(lower) < 4 or lower.endswith(("os", "ss", "us", "is")):
        return word
    if lower.endswith("ies") and len(lower) > 4:
        singular = lower[:-3] + "y"
    elif re.search(r"(?:ss|x|ch|sh|z)es$", lower):
        singular = lower[:-2]
    elif lower.endswith("s"):
        singular = lower[:-1]
    else:
        return word
    return singular if word.islower() else singular.capitalize()


def split_arguments(text: str) -> List[str]:
    """The arguments of a call's text, split at its top-level commas (not those inside
    brackets, angle brackets or a quoted string)."""
    arguments: List[str] = []
    current, depth, quote = "", 0, ""
    for char in text:
        if quote:
            quote = "" if char == quote else quote
        elif char in "\"'":
            quote = char
        # '<' opens a generic only after a name ('a < b' is no bracket), '>' closes one (not '->')
        elif char in "([{" or char == "<" and current[-1:].isalnum():
            depth += 1
        elif char in ")]}" or char == ">" and depth > 0 and current[-1:] != "-":
            depth -= 1
        elif char == "," and depth == 0:
            arguments.append(current)
            current = ""
            continue
        current += char
    return arguments + [current] if current.strip() else arguments


def call_labels(arguments: str) -> List[str]:
    """The argument labels of a call or signature's text, as Swift writes them: a labelled
    argument gives its label, an unlabelled one '_' ('systemName: "star"', '_:'), and no
    argument none ('Date()')."""
    if not arguments.strip():
        return []
    if SIGNATURE_LABELS_RE.fullmatch(arguments):
        return re.findall(r"([A-Za-z_]\w*)\s*:", arguments)
    labels = []
    for argument in split_arguments(arguments):
        labelled = re.match(r"\s*([A-Za-z_]\w*)\s*:(?!:)", argument)
        labels.append(labelled.group(1) if labelled else "_")
    return labels


def parse_call(query: str) -> Optional[Tuple[str, str, List[str]]]:
    """The type, member and argument labels a query that is a call names: 'Type(args)' and
    'Type<Generic>(args)' (member '': its initializers), 'Type.member(args)'; None for any
    other query. A failable initializer ('init?(') reads as 'init('."""
    query = FAILABLE_INIT_RE.sub("init", query)
    call = CALL_RE.fullmatch(query)
    if call:
        return call.group(1), "", call_labels(call.group(2))
    member = MEMBER_CALL_RE.fullmatch(query)
    if member:
        return member.group(1).split(".")[-1], member.group(2), call_labels(member.group(3))
    return None


def bracket_end(text: str, start: int) -> int:
    """The index after the bracket (parenthesis, square or angle) that text opens at start,
    with what it holds ('->' closes nothing); -1 when it isn't closed."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] in "([<":
            depth += 1
        elif text[i] in ")]" or text[i] == ">" and text[i - 1] != "-":
            depth -= 1
            if depth == 0:
                return i + 1
    return -1


def result_type_end(text: str, start: int) -> int:
    """The index after the Swift type written at start (a name with its dots, generic
    arguments and '?'/'!', a tuple, array or dictionary, 'some'/'any' before it, a function
    type or a composition with '->' / '&' after it), -1 when none is."""
    prefix = RESULT_TYPE_PREFIX_RE.match(text, start)
    i = prefix.end() if prefix else start
    name = re.compile(r"[A-Za-z_]\w*").match(text, i)
    if text[i:i + 1] and text[i] in "([":
        i = bracket_end(text, i)
    elif name:
        i = name.end()
    else:
        return -1
    while i >= 0:
        suffix = RESULT_TYPE_SUFFIX_RE.match(text, i)
        if suffix:
            i = suffix.end()
        elif text[i:i + 1] == "<":
            i = bracket_end(text, i)
        else:
            break
    if i < 0:
        return -1
    joined = re.compile(r"\s*(?:->|&)").match(text, i)
    return result_type_end(text, joined.end()) if joined else i


def declaration_selector(query: str) -> str:
    """The selector a query that is a Swift function or initializer declaration declares
    ('init(from decoder: Decoder)' -> 'init(from:)'; DECLARATION_HEAD_RE), '' for any other
    query. A parameter's label is the first of the names written before its colon ('_ tableView:
    UITableView' is '_'), and a parameter that is no 'name: Type' makes the query no declaration
    ('init(x)', as a call writes it)."""
    head = DECLARATION_HEAD_RE.match(query)
    if not head:
        return ""
    opening = head.end() - 1
    depth, closing = 0, -1
    for i in range(opening, len(query)):
        depth += {"(": 1, ")": -1}.get(query[i], 0)
        if depth == 0:
            closing = i
            break
    if closing < 0:
        return ""
    tail = DECLARATION_TAIL_RE.match(query, closing + 1)
    end = (result_type_end(query, tail.end()) if tail.group(1) else tail.end()) if tail else -1
    if end < 0 or query[end:].strip():
        return ""
    labels = []
    for parameter in split_arguments(query[opening + 1:closing]):
        label = PARAMETER_TWO_NAMES_RE.match(parameter) or PARAMETER_ONE_NAME_RE.match(parameter)
        if not label:
            return ""
        labels.append(label.group(1))
    return f"{head.group(1) or head.group(2)}(" + "".join(f"{label}:" for label in labels) + ")"


def type_search(name: str, filters: List[str]) -> Tuple[str, Dict[str, Any]]:
    """The types of a name and where their inherited members are."""
    return name, {"limit": SYMBOL_CANDIDATES, "distinct": "file_path",
                  "attributesToRetrieve": ["api_name", "kind", "file_path", IMPORTANCE_FIELD, ANCESTORS_FIELD],
                  "filter": " AND ".join(filters + [api_name_filter(name), TYPE_KINDS_FILTER])}


def type_pages(name: str, filters: List[str]) -> List[Dict]:
    """The types a call names, case and all, within the filters. At most CALL_TYPES_MAX
    with a directory that fits a filter value, the most linked first (importance), then
    those closest to their framework's root."""
    pages = [hit for hit in safe_search(*type_search(name, filters)).get("hits", []) if hit.get("api_name") == name
             and str(hit.get("file_path", "")).endswith(".md")
             and filter_value_bytes(hit["file_path"][:-3] + "/") <= MAX_FILTER_VALUE_BYTES]
    pages.sort(key=lambda hit: (-importance(hit), hit["file_path"].count("/")))
    return pages[:CALL_TYPES_MAX]


def call_relevance(hit: Dict[str, Any], directories: List[str], member: str, labels: List[str]) -> float:
    """The relevance of a page a call names, else 0.0. A page named for the call (the
    member's, or an initializer's, api_name) directly under one of the type's directories
    (type_pages, a directory may end in a hash: 'uitableviewdiffabledatasource-2euir'), titled with
    the call's labels ('init(systemName:)' for 'UIImage(systemName: "star")', a failable
    'init?(string:)' as 'init(string:)') is a full match (CALL_RELEVANCE). One whose labels
    hold the call's in order scores below it (CALL_LABELS_RELEVANCE: 'Color(red:green:blue:)'
    -> 'init(_:red:green:blue:opacity:)'; an initializer, by the number of labels more)."""
    name = member or "init"
    if hit.get("api_name") != name or str(hit.get("file_path", "")).rsplit("/", 1)[0] + "/" not in directories:
        return 0.0
    title = FAILABLE_INIT_RE.sub("init", str(hit.get("title", "")))
    relevance = title_call_relevance(title, name, labels)
    if relevance == CALL_LABELS_RELEVANCE and not member:
        extra = len(re.findall(r"(\w+):", title)) - len(labels)
        return round(CALL_LABELS_RELEVANCE - 0.001 * extra, 6)
    return relevance


def title_call_relevance(title: str, name: str, labels: List[str]) -> float:
    """The relevance of a page whose title is name's call with the labels: CALL_RELEVANCE for
    exactly those ('onChange(of:)'), CALL_LABELS_RELEVANCE when its labels hold the call's in
    order ('onChange(of:initial:_:)'; the arguments the call leaves out have a default),
    else 0.0."""
    if title == f"{name}(" + "".join(f"{label}:" for label in labels) + ")":
        return CALL_RELEVANCE
    title_labels = iter(re.findall(r"(\w+):", title))
    if labels and all(any(label == other for other in title_labels) for label in labels):
        return CALL_LABELS_RELEVANCE
    return 0.0


def bare_call_relevance(hit: Dict[str, Any], name: str, labels: List[str]) -> float:
    """The relevance of a page of a function called by its name alone (NamedPages.join_bare_call):
    title_call_relevance of its title. Pages that tie on it go by rank_hits' tie-breaks (a
    deprecated one after the others, then the more general), as the pages of a name's
    labels do."""
    return title_call_relevance(FAILABLE_INIT_RE.sub("init", str(hit.get("title", ""))), name, labels)


CallSearch = Callable[[str, List[str]], List[Dict[str, Any]]]


def call_pages(call: Tuple[str, str, List[str]], filters: List[str], search: CallSearch) -> Tuple[int, List[Dict]]:
    """The pages a call of a type names (parse_call: its initializers, or its member, with the
    labels), each with its call_relevance ('_call'), and how far up they were found (0: under
    the type, else under an ancestor, the nearest first)."""
    type_name, member, labels = call
    tiers = combined_tiers(type_pages(type_name, filters))
    starts = directory_filter(tiers)
    if not starts:
        return 0, []
    name = member or "init"
    words = " ".join(label for label in labels if label != "_") or name
    found = search(words, filters + [f"({starts})", api_name_filter(name)])
    for level, directories in enumerate(tiers):
        scored = []
        for hit in found:
            if relevance := call_relevance(hit, directories, member, labels):
                hit["_call"] = relevance
                scored.append(hit)
        if scored:
            return level, best_directory(scored, name)
    return 0, []


def bare_call_pages(call: Tuple[str, str, List[str]], filters: List[str], search: CallSearch) -> List[Dict]:
    """The pages of a function called by its name alone ('onChange(of:)') whose labels hold the
    call's, each with its bare_call_relevance ('_call')."""
    name, member, labels = call
    if member or not labels or not name[:1].islower() or name == "init":
        return []
    words = " ".join(label for label in labels if label != "_") or name
    pages = []
    for hit in search(words, filters + [api_name_filter(name)]):
        if relevance := bare_call_relevance(hit, name, labels):
            hit["_call"] = relevance
            pages.append(hit)
    return pages


def singular_relevance(hit: Dict[str, Any]) -> float:
    """The relevance of a type found by the singular of a plural name ('_singular': the
    singular and the hit's _rankingScore in the search for it): as the page named so would
    score for that name, times SINGULAR_FACTOR."""
    singular, ranking = hit["_singular"]
    return round(calculate_relevance_score(dict(hit, _rankingScore=ranking), singular, singular) * SINGULAR_FACTOR, 6)


def level_types(hits: List[Dict[str, Any]], word: str, query: str) -> None:
    """For a one-word name typed in lower case that types were looked up by without their
    prefix (word: NamedPages' unprefixed_word; query: the query searched), raise the
    '_relevance' of each type named so, with its prefix or without (its '_unprefixed', the
    name it was found by: UNPREFIXED_NAME_FIELD), to the best of the pages titled with the name (an exact
    title_boost on the query without the words naming the page's framework, as
    calculate_relevance_score compares). Such a type ('_leveled') goes before the other
    pages it ties with, then the more general page first (rank_hits): AppKit's NSColor
    before its 'Color' API collection, whose path is shorter. The query's other words ('Metal device', 'Foundation url') score the
    pages titled with the name apart, where the name alone scores them alike."""
    if not word or not word.islower():
        return
    titled = {id(hit): hit for hit in hits if not hit.get("_unprefixed") and title_boost(
        str(hit.get("title", "")), strip_sigils(without_framework_words(query, str(hit.get("framework", ""))))
    ) == TITLE_EXACT_BOOST}
    best = max((float(hit["_relevance"]) for hit in titled.values()), default=0.0)
    for hit in hits:
        if str(hit.get("_unprefixed", "")).lower() == word or (
                id(hit) in titled and hit.get("kind") in TYPE_KINDS):
            hit["_relevance"] = max(float(hit["_relevance"]), best)
            hit["_leveled"] = True


def level_inherited(hits: List[Dict[str, Any]]) -> None:
    """A member joined for several types takes at least the best of their relevances. Only one
    that is no better match than such a type goes after the pages it ties with ('_after_type')."""
    by_path = {hit.get("file_path"): hit for hit in hits}
    for hit in hits:
        for path in hit.get("_inherited_by") or []:
            if path in by_path and by_path[path]["_relevance"] >= hit["_relevance"]:
                hit["_relevance"] = by_path[path]["_relevance"]
                hit["_after_type"] = True


def level_members(hits: List[Dict[str, Any]]) -> None:
    relevance = {hit.get("file_path"): hit["_relevance"] for hit in hits}
    for hit in hits:
        if hit.get("_member_of") in relevance:
            named = (1 - TITLE_BOOST_MAX) + NAMED_SYMBOL_BOOST * float(hit.get("_rankingScore") or 0.0)
            hit["_relevance"] = max(hit["_relevance"], round(min(named, relevance[hit["_member_of"]] - 0.000001), 6))


def framework_filter(frameworks: List[str]) -> List[str]:
    """The filter for pages in any of frameworks ([] for none)."""
    if not frameworks:
        return []
    return ["framework IN [" + ", ".join(f'"{escape_filter_value(name)}"' for name in frameworks) + "]"]


def choose_part(hit: Dict[str, Any], query: str, with_content: bool) -> None:
    """A result from a page in several parts shows the part that best matches query.

    Search keeps one document per page (distinct), the first of those it scores alike, and
    every part carries the page's title, so a query holding the title's words ('in-app
    purchase App Store review guidelines') scores many parts alike. So the page's parts
    are searched for query and for its words the title doesn't hold (their scores only),
    and the hit becomes the part with the best score (to 0.01), then the best for those
    words, then the first. A part differs from the others only by its content (the
    indexer copies the page's fields to each), which is fetched by its id when the
    result shows it (with_content: not summary_mode)."""
    total = hit.get("total_chunks")
    path = str(hit.get("file_path", ""))
    if not (isinstance(total, int) and total > 1):
        return
    title_words = set(re.findall(r"\w+", str(hit.get("title", "")).lower()))
    words = [word for word in re.findall(r"\w+", strip_sigils(query).lower()) if word not in title_words]
    if not words or filter_value_bytes(path) > MAX_FILTER_VALUE_BYTES:
        return
    params: Dict[str, Any] = {"limit": total, "filter": f'file_path = "{escape_filter_value(path, max_length=None)}"',
                              "showRankingScore": True, "attributesToRetrieve": ["chunk_index", "id"]}
    try:
        found, found_rest = safe_multi_search([(query, params), (" ".join(words), params)])
        parts = found.get("hits", [])
        rest = {part.get("chunk_index"): float(part.get("_rankingScore") or 0.0)
                for part in found_rest.get("hits", [])}
        if not parts:
            return
        best = max(parts, key=lambda part: (round(float(part.get("_rankingScore") or 0.0), 2),
                                            rest.get(part.get("chunk_index"), 0.0), -int(part.get("chunk_index") or 0)))
        if best.get("chunk_index") == hit.get("chunk_index"):
            return
        if with_content:
            documents = safe_get_documents({"ids": [best.get("id")], "fields": ["content", "chunk_index"]})
            chosen = [dict(doc) for doc in documents.results]
            if not chosen or chosen[0].get("chunk_index") != best.get("chunk_index"):
                return
            hit["content"] = chosen[0].get("content", "")
    except Exception as e:
        # The part search already found stays shown
        logger.error(f"Part search failed for '{usage_text.scrub(query)}' in {path}: {e}")
        return
    hit["chunk_index"] = best.get("chunk_index")


def estimate_tokens(text: str) -> int:
    """Estimate token count (~4 chars per token)."""
    return len(text) // 4


def framework_dirs(root: str) -> Dict[str, str]:
    """The directories of the docs root by lowercased name ({'swift': 'Swift'}), listed
    once per root (an unreadable root gives {} and is listed again next time)."""
    if root not in _framework_dirs:
        try:
            _framework_dirs[root] = {name.lower(): name for name in os.listdir(root)}
        except OSError:
            return {}
    return _framework_dirs[root]


def local_page(candidate: str) -> Optional[str]:
    """The page a link candidate names (a normalized path, documentation/<framework>/...),
    with its framework directory in its case on disk, when that file is in the docs
    (DOCUMENTATION_PATH); else None, as for a path outside documentation/.

    Links lowercase the framework of a page in another one (../swift/equatable.md), and the
    image's file system is case-sensitive."""
    parts = candidate.split("/")
    if len(parts) < 3 or parts[0] != "documentation":
        return None
    parts[1] = framework_dirs(DOCUMENTATION_PATH).get(parts[1].lower(), parts[1])
    if not os.path.isfile(os.path.join(DOCUMENTATION_PATH, *parts[1:])):
        return None
    return "/".join(parts)


def without_disambiguation(path: str) -> str:
    """A page path without the DocC disambiguation suffix ending its file name
    ('…/text/init(_)-1a4oh.md' -> '…/text/init(_).md'; DISAMBIGUATION_SUFFIX_RE), else
    path as it is.

    Apple lists every overload of a symbol on its group page, and links to each by its
    suffixed path, but the preferred overload has no page of its own: its content is the
    group page, at the unsuffixed path. So a suffixed path that isn't in the docs falls
    back to that page (link_hints, expand_result)."""
    folder, slash, name = path.rpartition("/")
    match = DISAMBIGUATION_SUFFIX_RE.match(name)
    if match and (match.group(1).endswith(")") or any(char.isdigit() for char in match.group(2))):
        return f"{folder}{slash}{match.group(1)}.md"
    return path


def docs_path(path: str) -> str:
    path = re.split(r"[?#]", unquote(path[max(0, path.lower().find("documentation/")):]))[0].rstrip("/")
    path = ARGUMENT_LABELS_RE.sub(lambda match: match[0].replace(":)", ")").replace(":", ","), path)
    return path if path.lower().endswith(".md") else f"{path}.md"


def near_page(path: str) -> str:
    folder, _, name = path.rpartition("/")
    start = re.match(r"\w*", name)
    if path.count("/") < 2 or not start or len(start[0]) < NAME_PART_MIN:
        return ""
    prefix = f"{folder}/{start[0]}"
    if filter_value_bytes(prefix) > MAX_FILTER_VALUE_BYTES:
        return ""
    found = safe_search("", {"filter": f'file_path STARTS WITH "{escape_filter_value(prefix, max_length=None)}"',
                             "attributesToRetrieve": ["file_path"], "distinct": "file_path",
                             "limit": NEAR_PATHS_MAX}).get("hits", [])
    letters = re.sub(r"[\W_]", "", path.lower())
    pages = [str(page["file_path"]) for page in found
             if re.sub(r"[\W_]", "", str(page["file_path"]).lower()) == letters]
    return pages[0] if len(pages) == 1 else ""


def transform_internal_links(content: str, file_path: str) -> str:
    """The local links of the page at file_path made hints: the path of the page a link
    leads to, for expand_result, when that page is in the docs; else a search for the
    link's file name. A link with a URL scheme stays as it is.

    A link's destination, percent-encoded or not, is relative to the page's framework
    directory (the legacy base, how links have been written) or to the page itself
    (file-relative), and both are tried: a bare destination against the legacy base first,
    one starting with '../' against the page first, and one starting with './' only
    against the page (no legacy link starts so), so a link whose page is gone never
    resolves to a page of the same name at the framework's root. The hint leaves out the
    link's #fragment: expand_result takes a file path."""
    return link_hints(content, file_path)[0]


def link_hints(content: str, file_path: str) -> Tuple[str, List[Tuple[int, int]]]:
    """transform_internal_links' text, and where each local link went in it: the (start,
    end) of its hint, or of the link itself when it stays (summary_text cuts neither)."""
    parts = file_path.split("/")
    framework_dir = f"documentation/{parts[1]}" if len(parts) > 2 else ""

    def replace_link(match: "re.Match[str]") -> str:
        text, dest = match.group(1), match.group(2)
        if URL_SCHEME_RE.match(dest):
            return match.group(0)
        target = unquote(dest)
        candidates = [posixpath.normpath(posixpath.join(posixpath.dirname(file_path), target))]
        if framework_dir and not dest.startswith("./"):
            legacy = posixpath.normpath(f"{framework_dir}/{target}")
            candidates.insert(1 if dest.startswith("../") else 0, legacy)
        for candidate in candidates:
            page = local_page(candidate)
            if page:
                return f"{text} (-> expand_result: {page})"
        # A link to an overload the scraper wrote no page for: its group's preferred one
        for candidate in candidates:
            unsuffixed = without_disambiguation(candidate)
            page = local_page(unsuffixed) if unsuffixed != candidate else None
            if page:
                return f"{text} (-> expand_result: {page})"
        # The path's names, without a file-relative link's "." and ".." segments (the path
        # itself when it has no other) and without a disambiguation suffix, which no page's
        # text holds
        path = without_disambiguation(target).replace('.md', '')
        names = [name for name in path.split('/') if name not in ('', '.', '..')] or [path]
        search_term = ' '.join(names).replace('-', ' ')
        return f"{text} (-> search: {' '.join(search_term.split())})"

    pieces: List[str] = []
    spans: List[Tuple[int, int]] = []
    length = last = 0
    for match in LOCAL_LINK_RE.finditer(content):
        hint = replace_link(match)
        start = length + match.start() - last
        pieces += [content[last:match.start()], hint]
        spans.append((start, start + len(hint)))
        length, last = start + len(hint), match.end()
    pieces.append(content[last:])
    return "".join(pieces), spans


def summary_text(overview: str, file_path: str, max_chars: int = SUMMARY_CHARS) -> str:
    """A summary_mode result's overview: its local links made hints (transform_internal_links),
    then cut to max_chars, never inside a hint or a link (half of one is neither), and
    without a link the indexer's own cut left unclosed at its end."""
    text, spans = link_hints(overview, file_path)
    if len(text) > max_chars:
        spans += [match.span() for match in MARKDOWN_LINK_RE.finditer(text)]
        cut = max_chars
        while any(start < cut < end for start, end in spans):
            cut = min(start for start, end in spans if start < cut < end)
        text = text[:cut]
    return UNCLOSED_LINK_RE.sub("", text.rstrip()).rstrip()


def heading_words(text: str) -> str:
    """A heading's text, or the section name asked for, as extract_section compares them: lowercased,
    with '_' and runs of whitespace as one space (a name of page_sections, 'built_products_dir', is
    the heading 'BUILT_PRODUCTS_DIR')."""
    return " ".join(text.lower().replace("_", " ").split())


def extract_section(content: str, section_name: str) -> str:
    """A section of a page: the text under its heading, a line of level 2-6 (the '# ' line
    is the page's title: a property named 'parameters' would give its whole page), up to
    the next heading of the same or a higher level.

    Level-1 lines end no section: after the title they are comments in code. A section
    holds every deeper heading: DocC's '## Overview' its level-3 and level-4 headings,
    '## Topics' its '###' groups, HIG's '## Platform considerations' its '### macOS' and
    '#### …' (every DocC page is in the layout of render version 4, where Apple's content
    headings are at their own level)."""
    wanted = heading_words(section_name)
    heading = None
    fence = ""  # the open code block's fence character, "" outside one
    end = 0
    for line in content.split("\n"):
        end += len(line) + 1
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)[0]
            fence = "" if fence == marker else fence or marker
            continue
        found = None if fence else HEADING_LINE_RE.match(line)
        if found and heading_words(found.group(2)) == wanted:
            heading = found
            end -= 1
            break
    if not heading:
        return ""
    level = len(heading.group(1))
    body = content[end:]
    stop = re.search(rf'^#{{2,{level}}}\s', body, re.MULTILINE)
    return (body[:stop.start()] if stop else body).strip()


def escape_filter_value(value: str, max_length: Optional[int] = 100) -> str:
    """
    Escape and sanitize filter values to prevent injection.

    Args:
        value: The filter value to escape
        max_length: Maximum allowed length (default 100 chars; None = no truncation)

    Returns:
        Sanitized and escaped string safe for use in Meilisearch filters
    """
    if not value:
        return value

    # Truncate to max length to prevent abuse
    value = value[:max_length]

    # Remove any control characters
    value = ''.join(c for c in value if c.isprintable())

    # Escape backslashes first, then double quotes
    value = value.replace('\\', '\\\\').replace('"', '\\"')

    return value


def filter_value_bytes(value: str) -> int:
    """Length of a filter value as Meilisearch's 468-byte limit counts it: trimmed,
    NFKD-normalized and lowercased (verified on v1.49 and v1.60), as the indexer measures
    file_path (scripts/index_to_meilisearch.py: filter_value_bytes)."""
    return len(unicodedata.normalize("NFKD", value.strip()).lower().encode("utf-8"))


def cut_text(text: str, max_chars: int) -> str:
    """Cut text to at most max_chars, closing a code block the cut left open."""
    text = text[:max(0, max_chars)].rstrip()
    if text.count("```") % 2:
        text += "\n```"
    return text


def get_file_chunks(file_path: str) -> List[Dict[str, Any]]:
    """Every document of one file, in chunk order (empty if the file isn't indexed).

    The indexer stores a file over its chunk size as several documents (chunks), one
    piece each: joined with "\\n" in chunk_index order, they are the file.
    """
    params: Dict[str, Any] = {
        # Full path, never truncated: a cut path matches no document
        "filter": f'file_path = "{escape_filter_value(file_path, max_length=None)}"',
        "fields": EXPAND_FIELDS,
        "limit": FILE_CHUNKS_LIMIT,
    }
    results = safe_get_documents(params)
    if results.total > len(results.results):
        params["limit"] = results.total
        results = safe_get_documents(params)
    chunks = [dict(doc) for doc in results.results]

    # A filter compares paths ignoring case and Unicode forms, so it can also match
    # another file's documents: keep one file's, the path asked for when it's there
    paths = sorted({str(chunk.get("file_path", "")) for chunk in chunks})
    if len(paths) > 1:
        keep = file_path if file_path in paths else paths[0]
        chunks = [chunk for chunk in chunks if chunk.get("file_path", "") == keep]

    # An update deletes a changed file's old documents only after every add of the run (a
    # run that stops first leaves them until the next): until then the file has two runs'
    # documents. Keep the newest run's, which are all of the file (the indexer sends a
    # file's documents in one batch). index_gen is a fixed-width UTC timestamp; documents
    # without one (an index built before it) count as the oldest.
    newest = max(str(chunk.get("index_gen") or "") for chunk in chunks) if chunks else ""
    chunks = [chunk for chunk in chunks if str(chunk.get("index_gen") or "") == newest]

    chunks.sort(key=lambda chunk: chunk.get("chunk_index") or 0)
    return chunks


def link_url(url: str) -> str:
    """A result's URL as a markdown link holds it: every character a URL can't hold as it is
    percent-encoded (a space ends a link's destination: sourcekit-lsp's "Configuration
    File.md"), and its parentheses too when they don't pair up (Apple cuts a long symbol's
    URL inside its argument list, and an unclosed "(" leaves no link). Paired ones stay, as
    in Apple's URLs (init(_:)). The index's URL, as the scraper wrote it, is left as it is."""
    url = quote(url, safe=URL_SAFE_CHARACTERS)
    depth = 0
    for char in url:
        depth += {"(": 1, ")": -1}.get(char, 0)
        if depth < 0:
            break
    if depth:
        url = url.replace("(", "%28").replace(")", "%29")
    return url


def page_title(hit: Dict[str, Any]) -> str:
    """A page's title, as indexed; its file name for a page indexed without one (by an
    indexer before PROCESSOR_VERSION 4: a README that starts at '## ')."""
    name = posixpath.basename(str(hit.get("file_path") or "")).removesuffix(".md")
    return str(hit.get("title") or "") or name or "Untitled"


def page_headings(content: str) -> List[Tuple[str, str]]:
    """The headings of a page of level 2-6 outside code, in page order: each one's text and
    the section name expand_result's sections takes for it (the text lowercased with '_'
    for spaces, as in 'platform_considerations')."""
    headings: List[Tuple[str, str]] = []
    fence = ""  # the open code block's fence character, "" outside one
    for line in content.split("\n"):
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)[0]
            fence = "" if fence == marker else fence or marker
            continue
        heading = None if fence else HEADING_LINE_RE.match(line)
        if heading:
            headings.append((heading.group(2), "_".join(heading.group(2).lower().split())))
    return headings


def page_sections(content: str) -> List[str]:
    """The sections of a page expand_result's sections can name: the names of its headings
    (page_headings), each once, in page order."""
    return list(dict.fromkeys(name for _, name in page_headings(content)))


def split_before_headings(text: str, level: int) -> List[str]:
    """text cut before each of its headings of exactly this level outside code; the pieces
    joined with '\\n' are text."""
    pieces: List[str] = []
    current: List[str] = []
    fence = ""  # the open code block's fence character, "" outside one
    for line in text.split("\n"):
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)[0]
            fence = "" if fence == marker else fence or marker
        elif not fence and current and line.startswith("#" * level + " "):
            pieces.append("\n".join(current))
            current = []
        current.append(line)
    pieces.append("\n".join(current))
    return pieces


def section_windows(text: str) -> List[str]:
    """text in windows, in order, joined with '\\n' they are text: its '##' sections, and
    those over DISPLAY_WINDOW_BYTES split at their '###' ones, merged while a window stays
    within DISPLAY_WINDOW_BYTES (a section over it stays whole)."""
    pieces = [text]
    for level in (2, 3):
        pieces = [part for piece in pieces
                  for part in (split_before_headings(piece, level) if len(piece.encode()) > DISPLAY_WINDOW_BYTES
                               else [piece])]
    windows: List[str] = []
    current: List[str] = []
    size = 0
    for piece in pieces:
        piece_size = len(piece.encode()) + 1
        if current and size + piece_size > DISPLAY_WINDOW_BYTES:
            windows.append("\n".join(current))
            current, size = [], 0
        current.append(piece)
        size += piece_size
    windows.append("\n".join(current))
    return windows


def windowed_content(content: str, query: str, part: bool) -> str:
    """The content a default (full) result shows. A page of up to twice DISPLAY_WINDOW_BYTES
    shows whole. A longer one shows the text from the start of its window (section_windows)
    holding most of the query's words (the first of those that hold as many), cut to
    DISPLAY_WINDOW_BYTES characters, after a note naming the section and what expand_result
    reads it with. part: content is one part of a page (a result of a page in several)."""
    if len(content.encode()) <= 2 * DISPLAY_WINDOW_BYTES:
        return content
    windows = section_windows(content)
    if len(windows) < 2:
        return content
    words = [word for word in re.findall(r"\w+", strip_sigils(query).lower()) if word not in QUESTION_STOP_WORDS]

    def matched(window: str) -> int:
        tokens = set(re.findall(r"\w+", window.lower()))
        return sum(any(token == word or (len(word) >= TITLE_WORD_MIN and token.startswith(word))
                       for token in tokens) for word in words)

    best = max(range(len(windows)), key=lambda index: (matched(windows[index]), -index))
    # A window starts with a heading but the page's first (its title, at the page's start): named, and
    # expand_result's sections reads it when no other heading of the content is the same
    first = HEADING_LINE_RE.match(windows[best].split("\n", 1)[0])
    note = f"[Section {best + 1} of {len(windows)} of this {'part' if part else 'page'}"
    if first:
        note += f": {first.group(2)}"
        if [heading_words(text) for text, _ in page_headings(content)].count(heading_words(first.group(2))) == 1:
            note += f" (expand_result sections=[\"{'_'.join(first.group(2).lower().split())}\"])"
    start = sum(len(window) + 1 for window in windows[:best])
    return f"{note}; expand_result has the whole page]\n\n" + cut_text(content[start:], DISPLAY_WINDOW_BYTES)


def link_label(url: str) -> str:
    """A result link's label, named by the URL's host: "View on Apple Developer" only for
    Apple's own pages (the index also holds GitHub, MLX and coremltools docs)."""
    host = (urlsplit(url).hostname or "").removeprefix("www.")
    return f"View on {LINK_HOST_NAMES.get(host, host or 'source')}"


def unprefixed_relevance() -> float:
    """The relevance of a type found by its name without its prefix (UNPREFIXED_NAME_FIELD):
    a title that is the name but for case, with a full score (after a page titled with the
    name itself, before every other page)."""
    return round((1 - TITLE_BOOST_MAX) + UNPREFIXED_NAME_BOOST, 6)


MemberWant = Tuple[Dict, str, str]


class NamedPages:
    """The pages a (non-wildcard) query names that its top matches can miss, joined to them.

    Meilisearch matches words: a name the query spells differently from the index (as
    words, with '@', after its type, without its prefix), or a common name whose pages it
    scores alike, can leave the page asked for out of the top matches or below pages that
    hold the words apart. Each lookup searches for that name within the search's filters
    and, when the query names frameworks ('CareKit OCKTask', 'Metal device':
    named_frameworks), within them, using the rest of the query as the name:

    - a one-word name: the types (and, written '@Name' / '#Name', the macros) named so
      (only when the top matches were cut, or the query named a framework);
    - a name typed as words ('async image'): the types and frameworks it spells
      (spelled_name; scored by spelled_relevance), and with a framework named, also the
      whole query's ('photos picker' -> PhotosPicker, 'Translation session');
    - a one-word '@name' no type or macro has ('@escaping', '@objc'): a built-in
      attribute, which Swift's book documents, so 'name attribute' is searched instead;
    - 'Type.member' ('Product.purchase', 'DispatchQueue.main.async'): the member's pages
      under the type (dotted_member_pages; '_dotted' for calculate_relevance_score);
    - a member the type inherits ('Type member', 'Type.member', a call including an
      initializer): under the type, then its ancestors nearest first (member_tiers).
      On an index without the field, only the type's own directory is searched.
      Only explicit framework and platform filters restrict the ancestor lookup.
    - a query that is a framework's name, alone or with a descriptor word
      (MODULE_DESCRIPTOR_WORDS: 'Vision framework', 'AppIntents'): that framework's module
      page ('_module' for its relevance: MODULE_RELEVANCE);
    - a call as written in Swift ('UIImage(systemName:)', 'Int(_:)', 'Array<Int>(repeating:
      count:)', 'Decodable.init(from:)'): the pages of the type's initializers, or of the
      member, with those labels (parse_call; '_call', call_relevance);
    - a plural name of one word ('Swift optionals', 'TipKit tips'): the types named by its
      singular (singular_word; '_singular', singular_relevance), after a page titled with
      the plural itself. A framework (the search's or named) without such a type: its types
      named so after a prefix ('UIKit storyboards' -> UIStoryboard), else its functions named so
      ('SwiftUI sheets' -> sheet(isPresented:…)). Not its properties: those named 'window'
      or 'color' hold one thing of many types;
    - with a framework (the search's or named), the types named so without their prefix
      ('Button' in UIKit -> UIButton; 'Contacts store' -> CNContactStore, the words
      before the last also in the singular: singular_compound; '_unprefixed',
      unprefixed_relevance; level_types for a one-word name in lower case); a name typed
      as words also without a framework, in every one ('table view delegate'), and when the
      frameworks named have no page by the name ('persistent container');
    - an identifier typed inside a longer query ('replacement for NavigationView', 'view
      update cycle layoutSubviews'): the pages whose api_name it is, of any kind, join with
      a _rankingScore of 0 (join_identifiers; calculate_relevance_score ranks them last
      among the pages the query names), except a type of another framework when a framework
      named has a page titled with the name ('HIG TextField': its 'Text fields'). Not one
      starting in lower case that titles of articles use as a word: 'iPhone' and 'iPad' are
      products, though a few enum cases are named so ('_proper', product_name_searches);
    - a bare call that leaves out arguments with a default ('onChange(of:)',
      'tableView(_:cellForRowAt:)'): the pages of that name whose labels hold the call's in
      order (join_bare_call; '_call');
    - a framework named that has no page of a type's name, but whose pages link to pages of
      that name in other frameworks ('SwiftData #Predicate', 'SwiftUI UIView'): those pages
      (join_linked; '_outside': scored as the name).

    hits: the top matches, joined by the pages found; added: what joined them, for the
    results' total; attribute_search: the search run instead, if any."""

    def __init__(self, hits: List[Dict[str, Any]], query: str, filters: List[str],
                 search_params: Dict[str, Any], framework_given: bool, asked: str = "") -> None:
        self.hits = hits
        self.asked = asked
        self.query = query
        self.filters = filters
        self.search_params = search_params
        self.framework_given = framework_given
        self.added: List[str] = []
        self.attribute_search = ""
        self.unprefixed_word = ""  # the one-word name types were looked up by without a prefix (level_types)
        self.rest, self.frameworks = named_frameworks(query)
        self.name = strip_sigils(self.rest)
        self.sigil = sigil_kinds(self.rest)
        self.in_frameworks = self.filters + framework_filter(self.frameworks)
        self.position = {hit.get("file_path"): i for i, hit in enumerate(hits)}
        self.prefetched: Dict[str, Dict[str, Any]] = {}
        self.products: set[str] = set()  # the identifiers typed that are products' names (join_identifiers)

    def search_request(self, query: str, filters: List[str],
                       limit: int = SYMBOL_CANDIDATES) -> Tuple[str, Dict[str, Any]]:
        """The search (query, params) of search."""
        params = dict(self.search_params, limit=limit)
        params.pop("filter", None)
        if filters:
            params["filter"] = " AND ".join(filters)
        return query, params

    def run(self, query: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """A search's result: the one sent ahead by prefetch, else the search itself."""
        result = self.prefetched.pop(json.dumps((query, params), sort_keys=True), None)
        return result if result is not None else safe_search(query, params)

    def prefetch(self, searches: List[Optional[Tuple[str, Dict[str, Any]]]]) -> None:
        """Send independent searches as one request. Each lookup takes its result from
        the batch (run) as if the search were sent when needed.
        A lookup is None when nothing is to be looked up."""
        batch = [search for search in searches if search]
        if len(batch) > 1:
            for (query, params), result in zip(batch, safe_multi_search(batch)):
                self.prefetched[json.dumps((query, params), sort_keys=True)] = result

    def search(self, query: str, filters: List[str], limit: int = SYMBOL_CANDIDATES) -> List[Dict[str, Any]]:
        return list(self.run(*self.search_request(query, filters, limit)).get("hits", []))

    def join(self, hit: Dict[str, Any], replace: bool = False) -> bool:
        """Add hit unless its page is there (replace: put it in that page's place);
        whether it was added."""
        path = hit.get("file_path")
        if path in self.position:
            if replace:
                self.hits[self.position[path]] = hit
            return False
        self.position[path] = len(self.hits)
        self.hits.append(hit)
        return True

    def join_all(self, window_full: bool) -> None:
        # Words with an '@' spell no name (spelled_name), as words with any other character
        spelled = spelled_name(self.rest)
        spelled_names = [spelled, singular_compound(self.rest.split())]
        identifiers = self.typed_identifiers()
        product_names = self.product_name_searches(identifiers)
        wants = self.inherited_wants(set())
        planned = {id(page) for page in self.hits}
        inherited = self.inherited_search(wants)
        if spelled and not (self.framework_given or self.frameworks):
            # A name typed as words ('table view delegate'), no framework given or named:
            # the pages it spells (join_spelled), the types it names after a prefix
            # (join_unprefixed below) and the identifiers it holds (join_identifiers) are
            # all looked up, by the query alone
            self.prefetch([
                self.search_request(spelled, self.in_frameworks + [api_name_filter(spelled)]),
                unprefixed_search(spelled_names, self.in_frameworks, self.search_params),
                self.identifier_search(identifiers), inherited, *product_names])
        else:
            self.prefetch([self.identifier_search(identifiers), inherited, *product_names])
        one_word = bool(re.fullmatch(r"\w+", self.name))
        if one_word and (window_full or self.frameworks):
            self.join_types()
        elif spelled:
            self.join_spelled(spelled, self.in_frameworks)
        whole = spelled_name(self.query)
        if self.frameworks and whole and whole != spelled:
            self.join_spelled(whole, self.filters)
        if re.fullmatch(r"@\w+", self.rest.strip()):
            self.attribute_instead()
        for token in list(dict.fromkeys(DOTTED_NAME_RE.findall(self.name)))[:DOTTED_NAMES_MAX]:
            self.join_dotted(token)
        self.join_call()
        singular = singular_word(self.name) if not self.sigil else self.name
        if singular != self.name:
            self.join_singular(singular)
        if self.framework_given or self.frameworks:
            names = [self.name if one_word else spelled] + ([whole] if self.frameworks else [])
            names += [spelled_names[1] if spelled else ""]
            names += [singular_compound(self.query.split()) if self.frameworks and whole else ""]
            # A name written '@Name' asks for the kinds it can be (sigil_kinds), which the
            # pages titled with it may not be: no leveling (level_types)
            self.unprefixed_word = self.name if one_word and not self.sigil else ""
            self.join_unprefixed([name for name in names if name])
            if self.frameworks and whole and not any(
                    hit.get("_unprefixed") or hit.get("_spelled") for hit in self.hits):
                # No page named what the words spell within the frameworks they name: the
                # name may be one a word of it only looks like the framework's ('persistent
                # container' is NSPersistentContainer, not a page of the container framework)
                self.join_unprefixed([whole, singular_compound(self.query.split())], self.filters)
        elif spelled:
            # A name typed as words ('table view delegate'), no framework given or named
            self.join_unprefixed(spelled_names)
        self.join_module()
        self.join_identifiers(identifiers, product_names)
        self.join_bare_call()
        self.join_linked()
        if not self.attribute_search:
            self.join_inherited(wants, inherited)
            late = self.inherited_wants(planned)
            if late:
                self.join_inherited(late, self.inherited_search(late))
        self.join_type_members(identifiers)
        self.join_missing(identifiers)
        for hit in self.hits:
            if hit.get("api_name") in self.products:
                hit["_proper"] = True

    def inherited_wants(self, planned: set[int]) -> List[MemberWant]:
        """Types named with a member for which no direct child is already a hit."""
        if len(self.query.split()) < 2 or self.query == self.query.lower():
            return []
        candidates = [page for page in self.hits if id(page) not in planned] if planned else self.hits
        wants = []
        for page in candidates[:SYMBOL_CANDIDATES]:
            if page.get("kind") not in TYPE_KINDS:
                continue
            directory = str(page.get("file_path", "")).lower().removesuffix(".md")
            named = named_members(page, self.query, self.asked or self.query, self.hits)
            for member, cased in {option.name.lower(): option.name for option in named}.items():
                if filter_value_bytes(member) <= MAX_FILTER_VALUE_BYTES and not any(
                        str(hit.get("api_name", "")).lower() == member
                        and str(hit.get("file_path", "")).lower().rpartition("/")[0] == directory for hit in self.hits):
                    wants.append((page, member, cased))
        return wants

    def inherited_search(self, wants: List[MemberWant]) -> Optional[Tuple[str, Dict[str, Any]]]:
        """One search under all the named types and their ancestors, including own
        members that may be outside the top matches."""
        if not wants:
            return None
        starts = directory_filter(combined_tiers([page for page, *_ in wants]))
        if not starts:
            return None
        members = sorted({member for _, member, _ in wants})
        names = ", ".join(f'"{escape_filter_value(name, max_length=None)}"' for name in members)
        return self.search_request("", self.filters + [f"api_name IN [{names}]", f"({starts})"])

    def join_inherited(self, wants: List[MemberWant], search: Optional[Tuple[str, Dict[str, Any]]]) -> None:
        if not search:
            return
        found = self.run(*search).get("hits", [])
        joined = False
        for page, member, cased in wants:
            for hit in best_tier_pages(found, member_tiers(page), member, cased):
                if self.join(hit):
                    hit["_rankingScore"] = 0.0
                    joined = True
                else:
                    hit = self.hits[self.position[hit["file_path"]]]
                hit.setdefault("_inherited_by", []).append(page["file_path"])
        if joined:
            self.added.append("the members the types named inherit")

    def typed_identifiers(self) -> List[str]:
        """The words of a query of several words (none written '@Name' or '#Name') that are
        plainly identifiers (is_identifier), compared without the punctuation around them
        (NAME_EDGE_CHARS), neither a framework's name ('SwiftUI') nor a platform's."""
        words = self.query.split()
        if len(words) < 2 or SIGIL_RE.search(self.query):
            return []
        names = framework_keys().names
        return [word for word in dict.fromkeys(word.strip(NAME_EDGE_CHARS) for word in words)
                if is_identifier(word) and not names.get(framework_key(word)) and word.lower() not in PLATFORM_NAMES]

    def identifier_search(self, identifiers: List[str]) -> Optional[Tuple[str, Dict[str, Any]]]:
        """The search (query, params) for the pages whose api_name is one of identifiers
        (case and all), of any kind, within the search's filters; None without any."""
        if not identifiers:
            return None
        values = ", ".join(f'"{escape_filter_value(name, max_length=None)}"' for name in identifiers)
        return self.search_request(" ".join(identifiers), self.filters + [f"api_name IN [{values}]"])

    def product_name_searches(self, identifiers: List[str]) -> List[Tuple[str, Dict[str, Any]]]:
        """For each identifier starting in lower case (the first PRODUCT_NAMES_MAX), the search,
        within the search's filters, for titles of pages that are no symbols holding it. Apple
        writes some products so ('iPhone', 'iPad', 'iCloud'), in the titles of articles
        ('Designing for iPhone Duo'). A page titled with the name alone is a reference page
        without a kind (TVML's 'keyboardType'). join_identifiers compares how many titles hold
        the name with how many symbols are named so."""
        return [(name, {"limit": PRODUCT_NAME_TITLES, "filter": " AND ".join([*self.filters, kinds_filter(NON_SYMBOL_KINDS)]),
                        "attributesToSearchOn": ["title"], "attributesToRetrieve": ["title"], "distinct": "file_path"})
                for name in [name for name in identifiers if name[0].islower()][:PRODUCT_NAMES_MAX]]

    def join_identifiers(self, identifiers: List[str],
                         product_names: Iterable[Tuple[str, Dict[str, Any]]] = (),
                         found: Optional[List[Dict[str, Any]]] = None) -> None:
        # A name typed among other words ('NavigationView' in 'replacement for
        # NavigationView') is one word of the query, which Meilisearch matches like any other:
        # its page can be past the top matches. It joins them with a _rankingScore of 0 (it
        # matched none of the other words within them), which calculate_relevance_score
        # ranks last among the pages named so
        search = self.identifier_search(identifiers)
        if not search:
            return
        if found is None:
            found = self.run(*search).get("hits", [])
        for name, params in product_names:
            # A product is in more titles than symbols are named so ('iPhone': a few enum
            # cases). A member can be in a title too ('NSError userInfo Dictionary Keys'), but
            # many symbols have its name
            in_phrase = re.compile(rf"(?:^|.*\s){re.escape(name)}(?:\s.*|$)")
            titles = [str(page.get("title", "")) for page in self.run(name, params).get("hits", [])]
            in_titles = sum(title != name and bool(in_phrase.match(title)) for title in titles)
            if in_titles > sum(hit.get("api_name") == name and hit.get("kind") not in NON_SYMBOL_KINDS for hit in found):
                self.products.add(name)
        joined = False
        for hit in found:
            if (hit.get("api_name") not in identifiers or hit.get("api_name") in self.products
                    or hit.get("file_path") in self.position):
                continue
            # A type of another framework doesn't join when a framework named has the page for
            # that name ('HIG TextField' is HIG's 'Text fields', not SwiftUI's TextField)
            if self.frameworks and hit.get("framework") not in self.frameworks and self.has_titled_page(
                    str(hit.get("api_name"))):
                continue
            hit["_rankingScore"] = 0.0
            joined = self.join(hit) or joined
        if joined:
            self.added.append("the pages named " + " or ".join(f"'{name}'" for name in identifiers))

    def join_type_members(self, identifiers: List[str]) -> None:
        dotted = DOTTED_NAME_RE.findall(self.name)
        types = [hit for hit in self.hits if hit.get("kind") in TYPE_KINDS
                 and (hit.get("api_name") in identifiers or hit.get("title") in dotted)][:NAMED_TYPES_MAX]
        taken = {part.lower() for name in [*identifiers, *dotted] for part in name.split(".")}
        words = [word for word in content_words(self.rest)
                 if word not in taken and len(word) >= NAME_PART_MIN][:RETRIED_WORDS_MAX]
        folders = [str(hit.get("file_path", "")).lower().removesuffix(".md") for hit in types]
        starts = directory_filter([[f"{folder}/" for folder in folders if filter_value_bytes(folder) < MAX_FILTER_VALUE_BYTES]])
        if not starts or not words:
            return
        names = ", ".join(f'"{escape_filter_value(word, max_length=None)}"' for word in words)
        joined = False
        for hit in self.search("", self.filters + [f"api_name IN [{names}]", f"({starts})"]):
            folder = str(hit.get("file_path", "")).lower().rpartition("/")[0]
            if folder not in folders:
                continue
            if self.join(hit):
                hit["_rankingScore"] = 0.0
                joined = True
            else:
                hit = self.hits[self.position[hit["file_path"]]]
            hit["_member_of"] = types[folders.index(folder)]["file_path"]
        if joined:
            self.added.append("the members of the types named")

    def join_missing(self, identifiers: List[str]) -> None:
        found_names = {hit.get("api_name") for hit in self.hits}
        found_names.update(label for hit in self.hits for label in re.findall(r"(\w+):", str(hit.get("title", ""))))
        missing = [name for name in identifiers if name not in found_names and name not in self.products]
        search = self.identifier_search(missing) if len(self.query.split()) <= RETRIED_WORDS_MAX else None
        if search:
            pages: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
            for hit in self.search("", [search[1]["filter"]]):
                pages[str(hit.get("api_name"))].append(hit)
            self.join_identifiers(missing, found=[hit for name in missing for hit in pages[name][:NAMED_PAGES_MAX]])

    def has_titled_page(self, name: str) -> bool:
        """Whether a page of a framework named is titled with name (titled_with)."""
        return any(hit.get("framework") in self.frameworks and titled_with(str(hit.get("title", "")), name)
                   for hit in self.hits)

    def join_bare_call(self) -> None:
        # 'onChange(of:)', 'tableView(_:cellForRowAt:)': a function called by its name with
        # the labels of the arguments that have no default. Its pages are titled with more
        # labels ('onChange(of:initial:_:)'), which Meilisearch finds no better than any
        # page holding the words, so the pages of that name are searched for apart from the
        # query (join_call looks under the type and its ancestors)
        call = parse_call(self.query)
        if not call or any(hit.get("_call") for hit in self.hits):
            return
        joined = False
        for hit in bare_call_pages(call, self.filters, self.search):
            if hit.get("file_path") in self.position:
                self.hits[self.position[hit.get("file_path")]]["_call"] = hit["_call"]
            else:
                joined = self.join(hit) or joined
        if joined:
            self.added.append(f"the '{call[0]}' pages with those labels")

    def join_linked(self) -> None:
        # A framework named ('SwiftData #Predicate', 'SwiftUI UIView') that has no page of
        # the name asked for ('Predicate' is Foundation's) is not the whole answer: its pages
        # link to the pages of that name in other frameworks (LINKED_BY_FIELD), which join as
        # the name (the query's other words don't matter to them: '_outside'). Not when it
        # has the page (or the page that is that name's in its own words: 'HIG Button' is
        # HIG's 'Buttons'), nor for a name typed in lower case, which names no type
        if not self.frameworks or not re.fullmatch(r"\w+", self.name) or self.rest == self.rest.lower():
            return
        kinds = self.sigil or TYPE_KINDS
        name = self.name.lower()
        if any(hit.get("framework") in self.frameworks and hit.get("kind") in kinds
               and name in (str(hit.get("api_name", "")).lower(), str(hit.get("_unprefixed", "")).lower())
               for hit in self.hits) or self.has_titled_page(self.name):
            return
        if LINKED_BY_FIELD not in filterable_attributes():
            # (An index built before the field: no page is found so)
            return
        values = ", ".join(f'"{escape_filter_value(value, max_length=None)}"' for value in self.frameworks)
        kind_filter = kinds_filter(self.sigil) if self.sigil else TYPE_KINDS_FILTER
        joined = False
        for hit in self.search(self.name, self.filters + [api_name_filter(self.name), kind_filter,
                                                         f"{LINKED_BY_FIELD} IN [{values}]"]):
            if hit.get("framework") not in self.frameworks:
                hit["_outside"] = self.rest
                joined = self.join(hit, replace=True) or joined
        if joined:
            self.added.append(f"the pages named '{self.name}' that the frameworks named link to")

    def join_module(self) -> None:
        # The module page is titled with the name's words ('Vision', 'App Intents'), and a
        # query that holds the name once its framework words are removed
        # (without_framework_words) compares that title with only the rest ('framework'):
        # the page gets no title boost and ranks below pages about the name
        if SIGIL_RE.search(self.query):
            return
        words = self.query.split()
        core = [word for word in words if framework_key(word) not in MODULE_DESCRIPTOR_WORDS]
        names = framework_keys().names
        for spelled, bare in ((words, True), (core, False)):
            key = framework_key("".join(spelled))
            values = names.get(key, []) if 0 < len(spelled) <= FRAMEWORK_NAME_MAX_WORDS else []
            if values:
                break
        else:
            return
        # The values the name is (the value, or its last part: 'MLX-Swift', 'CareKit/CareKit')
        # as opposed to those it is only the group of ('mlx-swift/MLX'): a page titled with
        # the name itself ('MLX Swift') stays before the modules of the group
        named = {value for value in values if framework_key(value.rsplit("/", 1)[-1]) == key}
        found = False
        for hit in self.search("", self.filters + framework_filter(values) + ['kind = "module"'], limit=len(values) * 2):
            full = bare and hit.get("framework") in named
            hit["_module"] = MODULE_RELEVANCE if full else MODULE_DESCRIBED_RELEVANCE
            # A bare name goes before the pages it ties with (rank_hits)
            hit["_leveled"] = full
            found = self.join(hit, replace=True) or found
        if found:
            self.added.append("the module pages of the frameworks named")

    def join_types(self) -> None:
        # Meilisearch scores every page with the word as its title alike, in index order:
        # for a common name (String, Data, Color, State) the type's own page can be past
        # the top matches, so the types named so join them
        kinds = kinds_filter(self.sigil) if self.sigil else TYPE_KINDS_FILTER
        joined = [self.join(hit) for hit in self.search(
            self.name, self.in_frameworks + [api_name_filter(self.name), kinds])]
        if any(joined):
            self.added.append(f"the {'symbols' if self.sigil else 'types'} named '{self.name}'")

    def join_singular(self, singular: str) -> None:
        # A plural name ('Swift optionals', 'TipKit tips') can be the plural of a type's name.
        # Searched apart from the plural: its search doesn't return the pages that hold only
        # the singular, which the one for the singular scores by their title
        pages, sort = self.search(singular, self.in_frameworks + [api_name_filter(singular), TYPE_KINDS_FILTER]), "types"
        if not pages and (self.framework_given or self.frameworks):
            if self.join_unprefixed([singular]):
                return
            pages, sort = self.search(singular, self.in_frameworks + [
                api_name_filter(singular), kinds_filter(FUNCTION_KINDS)]), "functions"
        joined = False
        for found in pages:
            path = found.get("file_path")
            hit = self.hits[self.position[path]] if path in self.position else found
            hit["_singular"] = (singular, float(found.get("_rankingScore") or 0.0))
            joined = self.join(hit) or joined
        if joined:
            self.added.append(f"the {sort} named '{singular}'")

    def join_call(self) -> None:
        # 'UIImage(systemName:)', 'Int(_:)', 'Array<Int>(repeating:count:)', 'Decodable.init(from:)':
        # Meilisearch matches the type's name and the labels as words, which every page
        # holding them apart scores alike ('Int(_:)' has no word but 'Int'). So the pages of
        # that name under the types' directories are searched for, apart from the query
        call = parse_call(self.query)
        if not call:
            return
        type_name, member, _ = call
        level, pages = call_pages(call, self.filters, self.search)
        joined = False
        for hit in pages:
            if self.join(hit):
                joined = True
            else:
                self.hits[self.position[hit["file_path"]]]["_call"] = hit["_call"]
        if joined:
            if level:
                self.added.append(f"the '{member or 'init'}' pages {type_name} inherits")
            else:
                self.added.append(f"the initializers of '{type_name}'" if not member
                                  else f"the '{member}' pages of '{type_name}'")

    def join_spelled(self, spelled: str, filters: List[str]) -> None:
        # A name typed as words ('vision entitlement services', 'async image') is one word
        # in the index (Meilisearch doesn't split CamelCase), which the words match only
        # joined, and its typo rule counts each joined word as a typo: every page holding
        # the words apart outranks the named page, even within the top matches. So the
        # types and frameworks named what the words spell are searched by that name, and
        # replace or join the top matches (spelled_relevance)
        joined = False
        for hit in self.search(spelled, filters + [api_name_filter(spelled)]):
            if spells_title(str(hit.get("title", "")), spelled):
                hit["_spelled"] = True
                joined = self.join(hit, replace=True) or joined
        if joined:
            self.added.append(f"the pages named '{spelled}'")

    def attribute_instead(self) -> None:
        # '@name' that declares nothing in the docs is one of Swift's built-in attributes
        name = self.name.strip()
        if any(str(hit.get("api_name", "")).lower() == name.lower() and hit.get("kind") in ATTRIBUTE_KINDS
               for hit in self.hits):
            return
        search = f"{name} {ATTRIBUTE_SEARCH_WORD}"
        hits = self.search(search, self.filters, limit=int(self.search_params.get("limit") or SYMBOL_CANDIDATES))
        if hits:
            self.hits = hits
            self.position = {hit.get("file_path"): i for i, hit in enumerate(hits)}
            self.added = []
            self.attribute_search = search

    def join_dotted(self, token: str) -> None:
        # 'Type.member': Meilisearch splits the dot into words, so every page holding both
        # ranks alike (Product.PurchaseError before purchase(options:))
        flag = "whole" if self.name.strip() == token else "part"
        joined = False
        members = dotted_member_pages(token, self.in_frameworks, self.search_params)
        if not members and not (self.query.startswith(token + "(") and parse_call(self.query)):
            members = inherited_dotted_pages(token, self.hits, self.filters, self.search_params)
        for hit in members:
            path = hit.get("file_path")
            if path in self.position:
                known = self.hits[self.position[path]]
                if known.get("_dotted") != "whole":
                    known["_dotted"] = flag
            else:
                hit["_dotted"] = flag
                joined = self.join(hit) or joined
        if joined:
            self.added.append(f"the members '{token}' names")

    def join_unprefixed(self, names: List[str], filters: Optional[List[str]] = None) -> bool:
        """Join the types named so after a prefix; whether there are any."""
        # The note names what the joined types matched, in their own spelling ('ContactStore'),
        # not every spelling looked up ('Contactsstore', 'Contactstore')
        matched: List[str] = []
        pages = unprefixed_type_pages(names, self.in_frameworks if filters is None else filters,
                                      self.search_params, self.run)
        for hit in pages:
            path = hit.get("file_path")
            spelling = str(hit.get(UNPREFIXED_NAME_FIELD) or hit.get("api_name", ""))
            if path in self.position:
                self.hits[self.position[path]]["_unprefixed"] = spelling
            else:
                hit["_unprefixed"] = spelling
                if self.join(hit):
                    matched.append(spelling)
        if matched:
            self.added.append("the types named " + " or ".join(f"'{name}'" for name in dict.fromkeys(matched))
                              + " after a prefix")
        return bool(pages)


def platform_availability(availability: str, platform: str) -> str:
    """A page's availability line (scripts/metadata_extractor.py extract_availability: groups
    of platforms sharing a version, "iOS, iPadOS 16.0+; macOS 13.0+ (deprecated 15.0)") cut
    to what a search for one platform (lowercase) shows: that platform's entry ("iOS 16.0+"),
    and the deprecated entries of what is no platform (Swift, DriverKit: "Swift (deprecated
    4.1)"), which hold on every platform (platform_deprecation).
    The whole line when the search names no platform, or the page lists none of that name
    (a page that lists no platforms passes the filter)."""
    if not platform:
        return availability
    entries = []
    others = []
    for group in availability.split("; "):
        match = AVAILABILITY_GROUP_PATTERN.match(group)
        if match:
            rest = match.group("rest") or ""
            names = match.group("names").split(", ")
            entries += [name + rest for name in names if name.lower() == platform]
            others += [name + rest for name in names if name.lower() not in PLATFORM_NAMES and "(deprecated" in rest]
    return "; ".join(entries + others) if entries else availability


def availability_marks(availability: str) -> Dict[str, bool]:
    """Whether each entry of a page's availability line (lowercase name) is marked deprecated."""
    marks: Dict[str, bool] = {}
    for group in availability.split("; "):
        match = AVAILABILITY_GROUP_PATTERN.match(group)
        if match:
            deprecated = "(deprecated" in (match.group("rest") or "")
            for name in match.group("names").split(", "):
                marks[name.lower()] = marks.get(name.lower(), False) or deprecated
    return marks


def platform_deprecation(hit: Dict[str, Any], platform: str) -> None:
    """With a search's platform (lowercase), a hit whose availability marks some entries
    deprecated is deprecated if that platform's entry is marked ('deprecated' in the index
    is true for a summary, or for every entry marked), so a page deprecated on macOS only
    shows no label in a search for iOS, and one deprecated on iOS but not on visionOS has one.
    A page stays as the index has it when it:
    - has no entry for the platform, or only a deprecation summary and no marks;
    - has a deprecated entry that is no platform (Swift, DriverKit: 'flatMap(_:)'): that
      holds on every platform."""
    availability = str(hit.get("availability") or "")
    if not platform or "(deprecated" not in availability:
        return
    marks = availability_marks(availability)
    if platform not in marks or not any(marks.values()):
        return
    if any(deprecated for name, deprecated in marks.items() if name not in PLATFORM_NAMES):
        return
    hit["deprecated"] = marks[platform]
    if not marks[platform]:
        hit["deprecation"] = None


def part_label(hit: Dict[str, Any]) -> str:
    """"Part i of N" for a chunk of a file indexed as several documents, else ""."""
    index, total = hit.get("chunk_index"), hit.get("total_chunks")
    if isinstance(index, int) and isinstance(total, int) and total > 1:
        return f"Part {index + 1} of {total}"
    return ""


# =============================================================================
# SHARED WITH PCBPARTS: pcbparts-mcp copies this section byte for byte (its
# src/pcbparts_mcp/mcpkit.py). Fix it here first, then copy it there.
# =============================================================================

import contextlib
import inspect
import logging
import re
from typing import Any, Callable, Iterable, Iterator

from starlette.datastructures import Headers, MutableHeaders
from starlette.responses import PlainTextResponse, Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

_DOCSTRING_SECTION = re.compile(
    r"^(Args|Arguments|Parameters|Returns?|Raises|Yields|Notes?|Examples?|Attributes|See Also|Warning|Todo)\s*:\s*$",
    re.I)


def parse_docstring(fn: Callable[..., Any]) -> tuple[str | None, dict[str, str]]:
    """A tool's description and its arguments' descriptions, from its Google-style docstring:
    the text before the first section, and each Args entry. The docstring's own line wrapping
    is undone, since clients show these texts as they are: only a blank line breaks them."""
    doc = inspect.getdoc(fn)
    if not doc:
        return None, {}
    lines = doc.split("\n")
    head: list[str] = []
    i = 0
    while i < len(lines) and not _DOCSTRING_SECTION.match(lines[i]):
        head.append(lines[i])
        i += 1
    params: dict[str, str] = {}
    current: str | None = None
    indent = 0
    in_args = False
    for line in lines[i:]:
        section = _DOCSTRING_SECTION.match(line)
        if section:
            in_args = section.group(1).lower() in ("args", "arguments", "parameters")
            current = None
            continue
        if not in_args:
            continue
        entry = re.match(r"^\s{2,}(\*{0,2}\w+)(?:\s*\([^)]*\))?\s*:\s*(.*)$", line)
        if entry and (current is None or len(line) - len(line.lstrip()) <= indent):
            current = entry.group(1).lstrip("*")
            indent = len(line) - len(line.lstrip())
            params[current] = entry.group(2).strip()
        elif current and line.strip():
            params[current] += " " + line.strip()
    paragraphs = re.split(r"\n\s*\n", "\n".join(head).strip())
    return "\n\n".join(" ".join(paragraph.split()) for paragraph in paragraphs) or None, params


@contextlib.contextmanager
def keep_root_logging() -> Iterator[None]:
    """Keep the root logger as it is: MCPServer() calls logging.basicConfig (a Rich handler,
    INFO), which would also make the server's own basicConfig, if it runs later, a no-op."""
    root = logging.getLogger()
    level, handlers = root.level, list(root.handlers)
    try:
        yield
    finally:
        root.handlers[:] = handlers
        root.setLevel(level)


def _bare_host(host: str) -> str:
    """A Host header's host, lowercased and without its port."""
    host = host.lower()
    if host.startswith("["):
        return host.split("]")[0] + "]"
    return host.split(":")[0]


class HostGuard:
    """421 on every route for a Host that isn't one of allowed_hosts, localhost, 127.0.0.1 or
    [::1] (any port). Cors, outside it, answers CORS preflights first, whatever the Host: they
    serve nothing, and the request that follows gets the 421.

    The Host check is what stops DNS rebinding: a page whose own name an attacker made resolve
    to this server sends the attacker's name as its Host. Any Origin is accepted: the server is
    public, with no cookies or sessions, so a page on another site can do nothing a direct
    caller can't. (The MCP spec's rule to validate Origin protects local servers from DNS
    rebinding, which the Host check already stops.)"""

    def __init__(self, app: ASGIApp, allowed_hosts: Iterable[str]) -> None:
        self.app = app
        self.hosts = {_bare_host(host) for host in [*allowed_hosts, "localhost", "127.0.0.1", "[::1]"]}

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http" and _bare_host(Headers(scope=scope).get("host", "")) not in self.hosts:
            await PlainTextResponse("Misdirected Request", status_code=421)(scope, receive, send)
            return
        await self.app(scope, receive, send)


class NoGetStream:
    """405 at once for a GET on the MCP path: the server is stateless, so there is no stream to
    listen to (the SDK would hold an SSE stream open for each GET, one connection each)."""

    def __init__(self, app: ASGIApp, path: str) -> None:
        self.app = app
        self.path = path

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http" and scope["method"] == "GET" and scope["path"] == self.path:
            await PlainTextResponse("Method Not Allowed", status_code=405,
                                    headers={"Allow": "POST, DELETE"})(scope, receive, send)
            return
        await self.app(scope, receive, send)


class Cors:
    """CORS on the given paths, for MCP clients running in a web page on another site: an
    OPTIONS preflight gets 204 here, whatever the Host, before anything counts it, and every
    reply carries the headers, errors included (421, 413, 429), so the page can read them. The
    headers are set, replacing any the app set, never sent twice. Outermost, so it sees every
    reply."""

    HEADERS = {
        "Access-Control-Allow-Origin": "*",  # no credentials are used: a page's own Authorization works with *
        "Access-Control-Allow-Methods": "POST, GET, DELETE, OPTIONS",
        # Named one by one: a * here doesn't cover Authorization
        "Access-Control-Allow-Headers": ("Content-Type, Accept, Authorization, MCP-Protocol-Version, Mcp-Method, "
                                         "Mcp-Name, Mcp-Session-Id, Last-Event-ID"),
        "Access-Control-Expose-Headers": "Retry-After, MCP-Protocol-Version, Mcp-Session-Id",
        "Access-Control-Max-Age": "86400",
    }

    def __init__(self, app: ASGIApp, paths: Iterable[str]) -> None:
        self.app = app
        self.paths = frozenset(paths)

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or scope["path"] not in self.paths:
            await self.app(scope, receive, send)
            return
        if scope["method"] == "OPTIONS":
            await Response(status_code=204, headers=self.HEADERS)(scope, receive, send)
            return

        async def send_with_headers(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                for name, value in self.HEADERS.items():
                    headers[name] = value
            await send(message)

        await self.app(scope, receive, send_with_headers)


# =============================================================================
# END OF THE SECTION SHARED WITH PCBPARTS
# =============================================================================


# =============================================================================
# MCP SERVER SETUP
# =============================================================================

# Unexpected exceptions reach clients only as "Error executing tool <name>" (the SDK masks
# them); the details stay in the server log. ToolError messages are sent after that prefix.
with keep_root_logging():
    mcp = MCPServer(
        name="apple-docs",
        version=SERVER_VERSION,  # serverInfo.version
        # The tool list never changes: no 2026 subscriptions/listen streams (each would hold a
        # connection against uvicorn's limit_concurrency, like a GET stream, and carry nothing)
        subscriptions=False,
        middleware=[usage_stats.usage.middleware],
        instructions=(
            "xdocs searches Apple's developer documentation: API reference, articles, sample code and release "
            "notes. It also covers the Human Interface Guidelines, the App Store guidelines, the Swift "
            "documentation and Apple's open-source packages, such as MLX.\n\n"
            "It is updated twice a week, and results link to the original pages."
        ),
    )

_ToolFn = TypeVar("_ToolFn", bound=Callable[..., str])


def tool(annotations: ToolAnnotations) -> Callable[[_ToolFn], _ToolFn]:
    """Register fn as a tool as fastmcp 3 did: its description and its arguments'
    descriptions from its docstring (parse_docstring), text-only replies, and an unknown
    argument rejected (an AI that misspells a filter must not get unfiltered results)."""
    def register(fn: _ToolFn) -> _ToolFn:
        description, params = parse_docstring(fn)
        for name, text in params.items():
            fn.__annotations__[name] = Annotated[fn.__annotations__[name], Field(description=text)]
        # Private API, safe under the exact mcp pin: the public add_tool returns nothing
        registered = mcp._tool_manager.add_tool(
            fn, title=annotations.title, description=description, annotations=annotations,
            structured_output=False)
        model = registered.fn_metadata.arg_model
        model.model_config["extra"] = "forbid"
        model.model_rebuild(force=True)
        registered.parameters = model.model_json_schema(by_alias=True)  # additionalProperties: false
        # Pydantic's generated titles ("Query", "Framework") only repeat the argument names
        registered.parameters.pop("title", None)
        for argument in registered.parameters.get("properties", {}).values():
            argument.pop("title", None)
        return fn
    return register


# =============================================================================
# MCP TOOLS
# =============================================================================

@tool(ToolAnnotations(
    title="Search Apple Documentation",
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
))
def search_apple_docs(
    query: Annotated[str, Field(max_length=256)],
    framework: Annotated[str, Field(max_length=100)] = "",
    strict_framework: bool = False,
    platform: Annotated[str, Field(max_length=100)] = "all",
    limit: int = 10,
    relevance_threshold: float = 0.0,
    token_budget: int = 5000,
    summary_mode: bool = False,
    offset: int = 0
) -> str:
    """Search Apple's developer documentation (APIs, articles, sample code, web services, release
    notes), the HIG, the Swift book, docs.swift.org and Apple's open-source packages.

    Returns one result per page: title, framework, type, availability, path, link and an excerpt.
    With summary_mode=true the excerpt is the page's summary (about 125 tokens a result);
    otherwise each result carries the page's content, so only the results that fit token_budget
    are shown. A page over 12 KB shows its best-matching section, after a note naming it for
    expand_result's sections. A result from a very long page names its part ('Part 3 of 6'),
    which expand_result's part reads from.

    Args:
        query: Search query (e.g., 'Button', 'async await', 'NavigationStack', or a question).
            In a single word, '*' matches any characters and '?' one character ('UIView*',
            'UI*Controller', 'Button?'); '@' or '#' before a name asks for attributes and macros
            ('@State', '#Preview'); a Swift call ('onChange(of:)') or declaration ('init(from
            decoder: Decoder)') is searched by its name and argument labels
        framework: Only results from this framework or documentation set (list_frameworks lists
            them), ignoring case, spaces and punctuation: 'SwiftUI', 'core location', 'HIG' (Human
            Interface Guidelines), 'Swift-Book', 'App-Store', 'Swift-Org' (docs.swift.org), a
            package ('CareKit', 'swift-log') or its module ('CareKit/CareKitUI')
        strict_framework: Ignored; accepted for older clients
        platform: Only pages available on this platform: 'ios', 'ipados', 'macos', 'mac catalyst',
            'tvos', 'watchos', 'visionos', or 'all'. Availability shows that platform's entry, and
            Deprecated is judged for it (a Swift, DriverKit or summary-only deprecation holds
            everywhere). Pages that list no OS (Swift book, docs.swift.org, packages, MLX,
            web-service APIs) are always included
        limit: Number of results to show (1-20); fewer when they don't fit token_budget
        relevance_threshold: Minimum relevance score (0.0-1.0)
        token_budget: Response size limit in tokens (1000-25000)
        summary_mode: Each result shows a short summary instead of the page's content
        offset: Skip N results for pagination

    Returns:
        Formatted search results, one per page, with relevance scores
    """
    # Validate connection
    if not ensure_meilisearch_connection():
        raise ToolError("Unable to connect to search backend. Please try again in a moment.")

    # A pasted declaration is searched as the selector it declares
    original_query = query.strip()
    # A failable initializer ('URL.init?(string:)') is no wildcard
    query = FAILABLE_INIT_RE.sub("init", declaration_selector(query) or query)
    # '?' is a one-character wildcard only in single-word queries ('Button?');
    # in a multi-word query it's a question mark ('What is NavigationStack?')
    if '?' in query and len(query.split()) > 1:
        query = query.replace('?', ' ')
    query = query.strip()

    if not query:
        raise ToolError("Query cannot be empty")

    # Clamp values
    limit = min(20, max(1, limit))
    token_budget = min(MAX_TOKEN_BUDGET, max(1000, token_budget))
    offset = max(0, offset)
    framework = framework.strip()
    platform = platform.strip()
    platform_filter = platform.lower() if platform.lower() not in ("", "all") else ""

    # Handle wildcards
    has_wildcards = '*' in query or '?' in query
    wildcard_pattern = None
    same_case_pattern = None
    literal_chars = 0
    name_prefix = ""
    wildcard_kinds: Tuple[str, ...] = ()  # the kinds a pattern written '@State*' can match

    if has_wildcards:
        # '@State*', '#Preview?': the names without the sigil, of the kinds so written
        wildcard_kinds = sigil_kinds(query)
        query = strip_sigils(query)
        # fnmatch emits atomic groups, so a pattern can't backtrack
        # catastrophically (a hand-built '.*' per '*' let '******Q' freeze the
        # whole server). Runs of '*' collapse; '[' is escaped to stay literal.
        # Matched against lowercased fields (case-insensitive, as before); a name in
        # the pattern's own case ranks first (wildcard_matches).
        glob = re.sub(r'\*+', '*', query).replace('[', '[[]')
        wildcard_pattern = re.compile(fnmatch.translate(glob.lower()))
        # A pattern typed all in lower case says nothing about case: every case is its own
        same_case_pattern = re.compile(fnmatch.translate(glob), re.IGNORECASE if glob.islower() else 0)
        literal_chars = len(re.sub(r'[*?]', '', query))
        name_prefix = wildcard_prefix(query)
        query = query.replace('*', ' ').replace('?', ' ').strip() or "a"
    else:
        query = question_terms(original_query, query)

    # Build Meilisearch filter
    filters = []
    asked_framework = framework
    framework_note = unknown_framework(framework)
    if framework_note:
        framework = ""
    if framework:
        filters.append(framework_param_filter(framework))
    if platform_filter:
        # A page that lists no platforms (the Swift book, docs.swift.org, packages) is on every one
        filters.append(f'(platforms = "{escape_filter_value(platform_filter)}" OR platforms IS EMPTY)')
    if platform_filter and platform_filter not in [name.lower() for name in PLATFORMS]:
        # A platform no page has matches nothing (the reply names the platforms)
        return _build_no_results_response(original_query, asked_framework, platform if platform_filter else "", has_wildcards)

    # Search attributes
    attrs = ["title", "framework", "api_name", "overview", "url", "platforms", "kind", "deprecated",
             "deprecation", "file_path", "chunk_index", "total_chunks", "availability", IMPORTANCE_FIELD,
             INHERITED_FIELD]
    if not has_wildcards and ((len(query.split()) > 1 and query != query.lower()) or DOTTED_NAME_RE.search(query)):
        attrs.append(ANCESTORS_FIELD)
    if not summary_mode:
        attrs.append("content")

    window = max(100, limit * 5)  # results are ranked from this many top matches
    search_params = {
        "limit": window,
        "attributesToRetrieve": attrs,
        "showRankingScore": True,
        # One hit per file: its best-matching chunk, not every chunk of a long page
        "distinct": "file_path",
    }
    if filters:
        search_params["filter"] = " AND ".join(filters)

    names_total: Optional[int] = None  # names listed for a wildcard pattern's prefix
    added: List[str] = []  # the pages named by the query that joined the top matches
    attribute_search = ""  # the search a built-in attribute's name ran instead (NamedPages)
    unprefixed_word = ""  # the one-word name types were looked up by without a prefix (NamedPages)
    asked = original_query
    unmatched: List[str] = []
    elsewhere: List[str] = []
    try:
        hits = safe_search(query, search_params).get("hits", [])
        if not has_wildcards:
            held, unmatched = words_the_docs_hold(query, hits, filters)
            if held:
                asked = query = " ".join(held)
                hits = safe_search(query, search_params).get("hits", [])
        window_full = len(hits) >= window

        if has_wildcards and wildcard_pattern and same_case_pattern:
            # The pattern's literal text, searched as words, finds a name like
            # UIViewController (one word) only by its first letters, so the top matches
            # are joined by the pages whose name starts with the pattern's prefix
            kinds = [kinds_filter(wildcard_kinds)] if wildcard_kinds else []
            hits = wildcard_matches([hit for hit in hits if not wildcard_kinds or hit.get("kind") in wildcard_kinds],
                                    wildcard_pattern, same_case_pattern, literal_chars)
            if len(name_prefix) >= WILDCARD_PREFIX_MIN:
                listed, names_total = list_names_by_prefix(name_prefix, filters + kinds)
                seen = {hit.get("file_path") for hit in hits}
                for doc in wildcard_matches(listed, wildcard_pattern, same_case_pattern, literal_chars):
                    if doc.get("file_path") not in seen:
                        seen.add(doc.get("file_path"))
                        hits.append(dict(doc, _listed=True))
        else:
            named_pages = NamedPages(hits, query, filters, search_params, bool(framework), asked)
            named_pages.join_all(window_full)
            if not named_pages.hits:
                held, unmatched = name_parts(query, filters)
                if held:
                    asked = query = " ".join(held)
                    hits = safe_search(query, search_params).get("hits", [])
                    window_full = len(hits) >= window
                    named_pages = NamedPages(hits, query, filters, search_params, bool(framework), asked)
                    named_pages.join_all(window_full)
            hits, added, attribute_search = named_pages.hits, named_pages.added, named_pages.attribute_search
            unprefixed_word = named_pages.unprefixed_word
            elsewhere = symbols_elsewhere(symbols_missing(original_query, hits), framework) if framework else []
    except Exception as e:
        logger.error(f"Search failed for query '{usage_text.scrub(query)}': {e}")
        raise ToolError("Search temporarily unavailable. Please try again in a moment.") from e

    if not hits:
        return "\n".join([_build_no_results_response(
            original_query, asked_framework, platform if platform_filter else "", has_wildcards), *elsewhere])

    for hit in hits:
        platform_deprecation(hit, platform_filter)

    # Score and filter results (framework is already a hard filter in the
    # search, so strict_framework has nothing left to do). A wildcard match's
    # relevance is how closely its name fits the pattern (wildcard_matches).
    for hit in hits:
        if has_wildcards:
            continue
        if hit.get('_spelled'):
            hit['_relevance'] = spelled_relevance(hit)
        else:
            hit['_relevance'] = calculate_relevance_score(hit, query, asked)
            if hit.get('_unprefixed'):
                hit['_relevance'] = max(hit['_relevance'], unprefixed_relevance())
            if hit.get('_module'):
                hit['_relevance'] = max(hit['_relevance'], hit['_module'])
            if hit.get('_call'):
                hit['_relevance'] = max(hit['_relevance'], hit['_call'])
            if hit.get('_singular'):
                hit['_relevance'] = max(hit['_relevance'], singular_relevance(hit))
            if hit.get('_outside'):
                # A page of another framework a framework named links to: the name it is, as the
                # query's rest names it
                hit['_relevance'] = max(hit['_relevance'], calculate_relevance_score(hit, hit['_outside']))
    level_types(hits, unprefixed_word, query)
    if not has_wildcards:
        level_inherited(hits)
        level_members(hits)
    scored_hits = [hit for hit in hits if hit['_relevance'] >= relevance_threshold]

    if not scored_hits:
        if relevance_threshold > 0:
            closest = rank_hits(hits)[:CLOSEST_SHOWN]
            usage_stats.note(ranks={str(hit.get("file_path")): rank for rank, hit in enumerate(closest, 1)})
            return "\n".join([f"No results above relevance threshold {relevance_threshold}. The closest below it:",
                              *(f"   - {page_title(hit)} ({int(hit['_relevance'] * 100)}%): `{hit.get('file_path')}`"
                                for hit in closest)])
        return _build_no_results_response(original_query, asked_framework, platform if platform_filter else "", has_wildcards)

    scored_hits = rank_hits(scored_hits)
    if not has_wildcards:
        scored_hits = place_named_framework(member_before_type(scored_hits, query, asked), query)
    total_text = f"{len(scored_hits)} results"
    names_capped = names_total is not None and names_total > WILDCARD_NAME_LIMIT
    if names_total:
        # Every page whose name starts with the prefix was matched, unless there were more
        added = [f"the first {WILDCARD_NAME_LIMIT:,} of the {names_total:,} names starting with '{name_prefix}'"
                 if names_capped else f"every name starting with '{name_prefix}'"]
    if window_full:
        # Matches past the top ones were never seen, unless something else found them: a
        # title such as 'Publishers.Map' (api_name 'Map') comes only from the top matches
        total_text += f" (ranked from the top {window} matches" + "".join(f" and {part}" for part in added) + ")"
    elif names_capped:
        total_text += f" (matched against {added[0]})"

    paginated = scored_hits[offset:offset + limit]
    if not paginated:
        return f"No more results: offset {offset} is past the last of {total_text}."

    # A name listed by its prefix carries only its title and path: fetch what a result shows
    listed_paths = [str(hit.get("file_path")) for hit in paginated if hit.get("_listed")]
    if listed_paths:
        try:
            details = fetch_hits_by_path(listed_paths, filters, attrs)
        except Exception as e:
            logger.error(f"Search failed for query '{usage_text.scrub(query)}': {e}")
            raise ToolError("Search temporarily unavailable. Please try again in a moment.") from e
        for hit in paginated:
            if hit.get("_listed"):
                hit.update(details.get(str(hit.get("file_path")), {}))
                platform_deprecation(hit, platform_filter)

    # Build output ("Showing" line is filled in once we know what fit the budget)
    output = [f"Search Results: {original_query}", ""]

    if framework:
        output.append(f"Framework: {framework_param_label(framework)}")
    if framework_note:
        output.append(f"{framework_note} Results from every framework:" if framework_note.endswith("?")
                      else f"{framework_note}: results from every framework")
    if platform_filter:
        output.append(f"Platform: {platform}")
    output += elsewhere
    if unmatched:
        output.append(f"No match for {', '.join(repr(word) for word in unmatched)}: results for '{query}'")
    if attribute_search:
        name = attribute_search.split()[0]
        output.append(f"No type or macro is named '{name}': results for '{attribute_search}' "
                      "(Swift's built-in attributes are documented in The Swift Programming Language)")
    output.append("")

    # The reply's length in characters, counted whole (estimate_tokens of each piece,
    # floored and without the newlines joining them, undercounts), with room for the
    # "Showing" line and the longest "more results" footer, which are only written after
    # the results are chosen: neither can end past offset + limit
    showing = f"Showing {offset + 1}-{offset + limit} of {total_text}"
    footer = (f"\nToken budget reached. {len(scored_hits)} more results available. "
              f"Use offset={offset + limit} to continue")
    used = len("\n".join(output)) + len(showing) + 1 + len(footer)
    results_included = 0
    budget_reached = False

    # Results are numbered by overall rank, so numbers continue across pages
    for rank, hit in enumerate(paginated, offset + 1):
        if not has_wildcards:
            # Only for a result written out (choose_part's searches)
            choose_part(hit, query, not summary_mode)
        result_lines = []
        relevance = hit.get('_relevance', 0)

        result_lines.append(f"## {rank}. {page_title(hit)} ({int(relevance * 100)}%)")
        # A hit from a long page is one of its parts: expand_result's part reads it
        part = part_label(hit)
        availability = platform_availability(str(hit.get("availability") or ""), platform_filter)
        result_lines.append(f"Framework: {hit.get('framework', 'Unknown')} | Type: {hit.get('kind', '')}"
                            + (" | Deprecated" if hit.get("deprecated") else "")
                            + (f" | {part}" if part else "")
                            + (f" | Availability: {availability}" if availability else ""))
        if hit.get("file_path"):
            result_lines.append(f"Path: `{hit.get('file_path')}`")
        if hit.get("url"):
            result_lines.append(f"[{link_label(hit['url'])}]({link_url(hit['url'])})")
        result_lines.append("")

        body = ""
        if not summary_mode and hit.get("content"):
            # A long page shows the part of it that matches the query (windowed_content); a
            # wildcard pattern's literal words are the query's
            body = transform_internal_links(windowed_content(hit.get("content", ""), query, bool(part)),
                                            str(hit.get("file_path", "")))
        elif hit.get("overview"):
            # Its links as hints, as the content's and the deprecation's
            body = summary_text(str(hit["overview"]), str(hit.get("file_path", "")))
        if summary_mode and hit.get("deprecation"):
            # What to use instead, its links as hints (the content holds it as the page does)
            deprecation = transform_internal_links(str(hit["deprecation"]), str(hit.get("file_path", "")))
            body = "\n".join(["Deprecated: " + deprecation] + ([body] if body else []))

        result_text = "\n".join(result_lines + ([body] if body else []) + ["\n---\n"])

        # The result and the newline joining it
        if (used + len(result_text) + 1) // 4 > token_budget:
            if results_included > 0:
                # Stop at the first result that doesn't fit, so the next
                # offset resumes exactly here (nothing skipped or repeated)
                budget_reached = True
                break
            # A single result larger than the whole budget: truncate its body
            room = (token_budget - used // 4 - estimate_tokens("\n".join(result_lines)) - 60) * 4
            body = cut_text(body, room)
            body += (
                f"\n\n[Truncated to fit token_budget={token_budget}. "
                "Use expand_result with the Path above for the full document.]"
            )
            result_text = "\n".join(result_lines + [body, "\n---\n"])

        output.append(result_text)
        used += len(result_text) + 1
        results_included += 1

    shown_end = offset + results_included
    output[1] = f"Showing {offset + 1}-{shown_end} of {total_text}"
    remaining = len(scored_hits) - shown_end
    if remaining > 0:
        note = "Token budget reached. " if budget_reached else ""
        output.append(f"\n{note}{remaining} more results available. Use offset={shown_end} to continue")

    usage_stats.note(ranks={str(hit.get("file_path")): rank
                            for rank, hit in enumerate(paginated[:results_included], offset + 1)})
    return "\n".join(output)


def _build_no_results_response(query: str, framework: str, platform: str, has_wildcards: bool) -> str:
    """Build helpful response when no results found."""
    lines = [f"No results found for '{query}'"]
    if framework:
        lines.append(f"   Framework: {framework_param_label(framework)}")
    if platform and platform != "all":
        lines.append(f"   Platform: {platform}")
    lines.append("")
    lines.append("Suggestions:")
    prefix = wildcard_prefix(query) if has_wildcards else ""
    if has_wildcards and len(prefix) >= WILDCARD_PREFIX_MIN:
        # Such a pattern is matched against the names starting with its prefix already
        lines.append(f"   - Check the spelling, or use fewer literal characters (the pattern is matched "
                     f"against the API names starting with '{prefix}')")
    elif has_wildcards:
        lines.append("   - Try a pattern that starts with 2+ literal characters (e.g., UIView*, UI*Controller)")
    else:
        lines.append("   - Try simpler keywords")
        lines.append("   - Use wildcards: Button* or NSTable*")
    if framework:
        unknown = unknown_framework(framework)
        if unknown:
            lines.append(f"   - {unknown}")
            lines.append("   - list_frameworks lists every framework's name (its query filters them)")
        else:
            lines.append("   - Try without framework filter")
    if platform and platform != "all":
        if platform.lower() not in [name.lower() for name in PLATFORMS]:
            lines.append(f"   - '{platform}' is not a platform: use one of "
                         + ", ".join(name.lower() for name in PLATFORMS) + ", or all")
        else:
            lines.append("   - Try without platform filter")
    return "\n".join(lines)


@tool(ToolAnnotations(
    title="Expand Documentation Result",
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
))
def expand_result(
    file_path: Annotated[str, Field(max_length=1024)],
    sections: Optional[Annotated[List[Annotated[str, Field(max_length=64)]], Field(max_length=20)]] = None,
    framework: Annotated[str, Field(max_length=100)] = "",
    part: int = 0
) -> str:
    """Get full documentation for a symbol or file.

    A page too long for one response comes in parts: a reply holds as many whole parts
    as fit and ends with which ones (e.g. 'Parts 1-4 of 12 of `<path>`') and the part
    to pass with that path for the rest (part=5).

    Args:
        file_path: Symbol name (e.g., 'Button') or file path from search results
        sections: Specific sections to include (e.g., ['overview', 'declaration']), taken from the
            whole page (part is ignored); a name the page has no section for is reported with
            the names it has
        framework: Framework to look a symbol up in, named as in search_apple_docs ('SwiftUI',
            'CareKit'), for names in many frameworks ('List', 'Text', 'View'). Ignored for file paths
        part: Part of a long page to start from, from 1 (a search result from a long page shows
            its part, e.g. 'Part 3 of 6'); the reply holds it and as many of the next parts as
            fit. Default 0: the whole page if it fits in one response, else from part 1

    Returns:
        Full documentation content
    """
    # Validate connection
    if not ensure_meilisearch_connection():
        raise ToolError("Unable to connect to search backend. Please try again in a moment.")

    sections = sections or []
    framework = framework.strip()
    part = max(0, part)
    input_value = file_path.strip().strip('`').strip()
    if not input_value:
        raise ToolError("file_path is required")

    # Anything that isn't a path is a symbol name, including lowercase ones
    # like 'withAnimation' or 'viewDidLoad'
    is_symbol = '/' not in input_value and not input_value.lower().endswith('.md')
    ambiguity_note = ""
    fallback_note = ""  # a path not in the docs, and the page shown instead

    try:
        if is_symbol:
            # '@State' and '#Preview' are State and Preview, of the kinds so written
            sigil = sigil_kinds(input_value)
            name = strip_sigils(input_value).strip() or input_value
            hits, named_frameworks = symbol_candidates(name, framework,
                                                       kinds_filter(sigil) if sigil else TYPE_KINDS_FILTER)
            match = pick_symbol(hits, name, sigil)
            if not match and not sigil and DOTTED_NAME_RE.fullmatch(name):
                # 'Product.purchase': the member under its type (a dotted title, such as
                # 'Publishers.Map', is matched above)
                members = dotted_member_pages(name, [framework_param_filter(framework)]
                                              if framework else [], {"attributesToRetrieve": SYMBOL_FIELDS,
                                                                     "distinct": "file_path"}, expand=True)
                name = name.rsplit(".", 1)[1]
                match = pick_symbol(members, name)
                if match:
                    hits, named_frameworks = members, []
            call = None if match or sigil else parse_call(name)
            if call:
                pages = called_pages(call, [framework_param_filter(framework)] if framework else [])
                if pages:
                    match, hits, named_frameworks = pages[0], pages, []
                    name = call[1] or str(match.get("api_name", ""))

            if not match:
                suggestions = [f"   - {h.get('api_name', h.get('title'))} ({h.get('framework')})" for h in hits[:5]]
                output = [f"Symbol '{input_value}' not found" + (f" in framework '{framework}'" if framework else "")]
                first_name = re.match(r"[@#]?\w+", input_value)
                output += symbols_elsewhere([first_name.group()], framework) if framework and first_name else []
                if suggestions:
                    output.extend(["", "Similar:"] + suggestions)
                return "\n".join(output)

            hit = match
            if not framework:
                # Same name in other frameworks (a candidate's title, or any page's api_name):
                # say so, so the caller can pick one
                title = hit.get("title", "").lower()
                # (Written '@Name', only the pages of the kinds so written)
                others = sorted(({
                    h.get("framework", "") for h in hits
                    if (h.get("title", "").lower() == title
                        or h.get("title", "").lower().startswith(name.lower() + "("))
                    and (not sigil or h.get("kind") in sigil)
                } | (set() if sigil else set(named_frameworks))) - {hit.get("framework", "")})
                if others:
                    named = ", ".join(others[:AMBIGUITY_FRAMEWORKS_SHOWN]) + (
                        f" and {len(others) - AMBIGUITY_FRAMEWORKS_SHOWN} more"
                        if len(others) > AMBIGUITY_FRAMEWORKS_SHOWN else "")
                    ambiguity_note = (
                        f"Note: '{input_value}' also matches pages in {named}; showing "
                        f"{hit.get('framework', 'Unknown')}. Pass framework (e.g. framework=\"{others[0]}\") "
                        "to choose another."
                    )
            # The hit is one chunk of its page: the page is all of them
            chunks = get_file_chunks(hit["file_path"]) if hit.get("file_path") else []
        else:
            # File path lookup
            relative_path = input_value
            if input_value.startswith('/') and 'documentation/' in input_value:
                relative_path = input_value[input_value.find('documentation/'):]

            path_bytes = filter_value_bytes(relative_path)
            if path_bytes > MAX_FILTER_VALUE_BYTES:
                raise ToolError(
                    f"file_path is too long ({path_bytes} bytes; "
                    f"max {MAX_FILTER_VALUE_BYTES}). Use the Path shown in search results."
                )

            chunks = []
            for path in dict.fromkeys((relative_path, docs_path(relative_path))):
                if chunks or filter_value_bytes(path) > MAX_FILTER_VALUE_BYTES:
                    break
                chunks = get_file_chunks(path)
                unsuffixed = without_disambiguation(path)
                if not chunks and unsuffixed != path:
                    # An overload with no page of its own: its group's preferred one
                    chunks = get_file_chunks(unsuffixed)
                    if chunks:
                        fallback_note = (f"`{relative_path}` is not in the docs (an overload with no page of "
                                         f"its own): showing `{chunks[0].get('file_path', unsuffixed)}`, the page "
                                         "of that symbol's overloads.")
            if not chunks:
                near = near_page(docs_path(relative_path))
                chunks = get_file_chunks(near) if near else []
                if chunks:
                    fallback_note = f"`{relative_path}` is not in the docs: showing `{near}`, the page with those letters."
            if not chunks:
                parent = docs_path(relative_path).rpartition("/")[0] + ".md"
                return f"File not found: {relative_path}" + (
                    f"\nThe page above it is `{parent}`" if parent.count("/") > 1 and get_file_chunks(parent) else "")

    except ToolError:
        raise
    except Exception as e:
        logger.error(f"Expand failed for '{usage_text.scrub(file_path)}': {e}")
        raise ToolError("Unable to retrieve documentation. Please try again in a moment.") from e

    pieces = [chunk.get("content") or "" for chunk in chunks]
    if not any(pieces):
        return "No content available"
    doc_path = chunks[0].get("file_path", "")
    usage_stats.note(opened=doc_path)
    notes = [note for note in (fallback_note, ambiguity_note) if note]

    if sections:
        # From the whole page, so a section that spans two chunks comes whole
        content = "\n".join(pieces)
        output = [f"# {page_title(chunks[0])}", ""]
        available = page_sections(content)
        # Each section's heading as the page writes it ('BUILT_PRODUCTS_DIR', not 'Built_Products_Dir'):
        # the first of its name, the one extract_section reads
        written: Dict[str, str] = {}
        for text, _ in page_headings(content):
            written.setdefault(heading_words(text), text)
        missing = []
        for section in sections:
            section_content = transform_internal_links(extract_section(content, section), doc_path)
            if section_content:
                output.append(f"## {written.get(heading_words(section), section.title())}")
                output.append(section_content)
                output.append("")
            elif "_".join(section.lower().replace("_", " ").split()) not in available:
                missing.append(section)
        if missing:
            # Name what the page has, so the next call can ask for it
            listed = ", ".join(available[:SECTIONS_LISTED]) + (
                f" and {len(available) - SECTIONS_LISTED} more" if len(available) > SECTIONS_LISTED else "")
            notes.insert(0, f"No section {', '.join(repr(name) for name in missing)} in `{doc_path}`. "
                         + (f"Its sections: {listed}." if available else
                            "It has no sections: expand_result without sections returns it whole."))
        text = "\n".join(output)
        if estimate_tokens(text) > EXPAND_TOKEN_CAP:
            text = cut_text(text, EXPAND_TOKEN_CAP * 4) + (
                "\n\n[Truncated to fit one response. Read the whole page in parts: "
                f"expand_result(file_path=\"{doc_path}\", part=1).]\n"
            )
        return "\n".join([text] + (["---"] + notes if notes else []))

    total_parts = len(pieces)
    if part > total_parts:
        return f"No part {part}: `{doc_path}` has {total_parts} part{'' if total_parts == 1 else 's'}."

    text = transform_internal_links("\n".join(pieces), doc_path)
    if part or estimate_tokens(text) > EXPAND_TOKEN_CAP:
        first = last = part or 1
        if total_parts > 1:
            # Parts are the page's chunks, so a search result's "Part i of N" is part=i
            # here: the reply holds that part and, whole, as many of the next as fit
            texts = [transform_internal_links(pieces[first - 1], doc_path)]
            while last < total_parts:
                more = texts + [transform_internal_links(pieces[last], doc_path)]
                if estimate_tokens("\n".join(more)) > EXPAND_TOKEN_CAP:
                    break
                texts, last = more, last + 1
            text = "\n".join(texts)
            notes.insert(0, (
                (f"Part {first}" if first == last else f"Parts {first}-{last}")
                + f" of {total_parts} of `{doc_path}`"
                + (": the page is too long for one response" if not part else "")
                + (f". For the next part, pass this file_path with part={last + 1}."
                   if last < total_parts else " (the end of the page).")
            ))
        if estimate_tokens(text) > EXPAND_TOKEN_CAP:
            # Chunks are at most ~52 KB (~13K tokens), but an index built by an older
            # indexer can hold longer ones
            text = cut_text(text, EXPAND_TOKEN_CAP * 4) + (
                "\n\n[Truncated: this part is longer than one response allows.]"
            )

    if notes:
        return f"{text}\n\n---\n" + "\n".join(notes)
    return text


@tool(ToolAnnotations(
    title="List Apple Frameworks",
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
))
def list_frameworks(query: Annotated[str, Field(max_length=256)] = "") -> str:
    """List the frameworks and documentation sets (e.g. HIG, Swift-Book, Swift packages) with their page counts.

    Args:
        query: Only names containing this, ignoring case and punctuation (e.g., 'UI', 'swift org')

    Returns:
        Formatted list of frameworks with page counts
    """
    # Validate connection first
    if not ensure_meilisearch_connection():
        raise ToolError("Unable to connect to search backend. Please try again in a moment.")

    framework_counts = get_framework_counts()
    if not framework_counts:
        return "No frameworks found. The search index may be rebuilding - please try again in a moment."

    if query:
        # By the name as typed, or as a query names a framework (letters and digits compared:
        # 'swift org' is Swift-Org, 'core data' CoreData)
        query_key = framework_key(query)
        filtered = {k: v for k, v in framework_counts.items()
                    if query.lower() in k.lower() or (query_key and query_key in framework_key(k))}
    else:
        filtered = framework_counts

    sorted_frameworks = sorted(filtered.items(), key=lambda x: (-x[1], x[0]))

    output = []
    if query:
        output.append(f"Frameworks matching '{query}' ({len(sorted_frameworks)} of {len(framework_counts)}):")
    else:
        output.append(f"Available Frameworks ({len(sorted_frameworks)}):")
    output.append("")

    for i, (fw, count) in enumerate(sorted_frameworks, 1):
        output.append(f"   {i:3d}. {fw:<30} ({count:,} {'page' if count == 1 else 'pages'})")

    output.extend(["", "Use: search_apple_docs(query=\"Button\", framework=\"SwiftUI\")"])
    return "\n".join(output)


@tool(ToolAnnotations(
    title="Server Version",
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
))
def get_version() -> str:
    """Get server version and status.

    Returns:
        Version info and Meilisearch status
    """
    # Check connection status
    connection_ok = ensure_meilisearch_connection()
    counts = get_framework_counts() if connection_ok else {}
    total_pages = sum(counts.values())

    status = "Connected" if connection_ok and meili_index else "Disconnected"
    if not connection_ok:
        status = "Reconnecting..."

    return f"""**Apple Docs MCP Server** v{SERVER_VERSION}

**Status:**
   Meilisearch: {status}
   Frameworks: {len(counts)}
   Pages: {total_pages:,}

**Tools:** search_apple_docs, expand_result, list_frameworks, get_version"""


# =============================================================================
# RATE LIMITING MIDDLEWARE
# =============================================================================

from starlette.applications import Starlette
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import JSONResponse as StarletteJSONResponse, Response
from starlette.types import ASGIApp


Network = ipaddress.IPv4Network | ipaddress.IPv6Network


def load_platform_networks(cidrs: str, ranges_file: str) -> List[Network]:
    """The AI platforms' published connector addresses: the comma-separated cidrs (Anthropic's)
    and the prefixes of ranges_file, OpenAI's chatgpt-connectors.json ({"prefixes":
    [{"ipv4Prefix": ...} or {"ipv6Prefix": ...}]}). An entry that doesn't parse is skipped,
    and a missing or malformed file adds nothing (each with a warning): their addresses then
    get the ordinary limit, which never stops the server."""
    networks: List[Network] = []
    for cidr in (c.strip() for c in cidrs.split(",")):
        if cidr:
            try:
                networks.append(ipaddress.ip_network(cidr, strict=False))
            except ValueError:
                logger.warning(f"PLATFORM_CIDRS: skipping {cidr!r}, not a network")
    try:
        with open(ranges_file, encoding="utf-8") as f:
            data = json.load(f)
        prefixes = data["prefixes"]
        dated = data.get("creationTime", "undated")
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"OpenAI connector ranges not loaded from {ranges_file}: {e}")
        return networks
    if not isinstance(prefixes, list):
        logger.warning(f"OpenAI connector ranges not loaded from {ranges_file}: 'prefixes' is not a list")
        return networks
    loaded = 0
    for prefix in prefixes:
        value = (prefix.get("ipv4Prefix") or prefix.get("ipv6Prefix")) if isinstance(prefix, dict) else None
        try:
            networks.append(ipaddress.ip_network(str(value), strict=False))
            loaded += 1
        except ValueError:
            logger.warning(f"{ranges_file}: skipping prefix {prefix!r}")
    logger.info(f"OpenAI connector ranges: {loaded} prefixes from {ranges_file} ({dated})")
    return networks


def is_private_address(host: str) -> bool:
    """A private or loopback address: our own proxy's (Caddy reaches the server over Docker's
    network), never a caller's from the internet."""
    try:
        return ipaddress.ip_address(host).is_private
    except ValueError:
        return False


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Rate limiting per client address, with API key bypass and a separate (higher) limit
    for the AI platforms' published connector addresses."""

    def __init__(self, app: ASGIApp, requests_per_minute: int = 30, api_key: str = "",
                 platform_requests_per_minute: int = 0, platform_networks: Tuple[Network, ...] = ()):
        super().__init__(app)
        self.requests_per_minute = requests_per_minute
        self.platform_requests_per_minute = platform_requests_per_minute or requests_per_minute
        self.platform_networks = tuple(platform_networks)
        self.api_key = api_key
        self.request_counts: Dict[str, List[float]] = defaultdict(list)
        # Each address's limit, once looked up (scanning ~300 networks takes ~0.2 ms); cleared
        # with the stale entries, so it holds only addresses seen in the last few minutes
        self._limits: Dict[str, int] = {}
        self._last_cleanup = time.time()
        self._cleanup_interval = 300  # Clean up all stale entries every 5 minutes

    def _get_client_ip(self, request: Request) -> str:
        # X-Forwarded-For is trusted only from our proxy, a private address: from anyone
        # else (a caller reaching the server's port directly) it's whatever they wrote, and
        # would let them rotate rate-limit buckets or pose as a platform address. From the
        # proxy, the RIGHTMOST token: Caddy appends the real client IP as the last value,
        # while leftmost tokens are client-supplied. A token that isn't an address (it keys
        # the buckets and the log line) counts as the proxy's own
        peer = request.client.host if request.client else "unknown"
        forwarded = request.headers.get("x-forwarded-for")
        if forwarded and is_private_address(peer):
            try:
                return str(ipaddress.ip_address(forwarded.split(",")[-1].strip()))
            except ValueError:
                return peer
        return peer

    def _limit_for(self, client_ip: str) -> int:
        """The per-minute limit of client_ip: the platforms' for their published addresses."""
        limit = self._limits.get(client_ip)
        if limit is None:
            limit = self.requests_per_minute
            if self.platform_networks:
                try:
                    address = ipaddress.ip_address(client_ip)
                    if any(address in network for network in self.platform_networks):
                        limit = self.platform_requests_per_minute
                except ValueError:
                    pass
            self._limits[client_ip] = limit
        return limit

    def _is_authenticated(self, request: Request) -> bool:
        if not self.api_key:
            return False
        auth = request.headers.get("authorization", "")
        if auth.startswith("Bearer "):
            return secrets.compare_digest(auth[7:], self.api_key)
        return False

    def _cleanup_stale_entries(self, now: float, window_start: float) -> None:
        """Remove all stale entries from all IPs to prevent memory growth."""
        stale_ips = []
        for ip, timestamps in self.request_counts.items():
            # Filter old timestamps
            self.request_counts[ip] = [t for t in timestamps if t > window_start]
            # Mark empty entries for removal
            if not self.request_counts[ip]:
                stale_ips.append(ip)
        # Remove empty entries
        for ip in stale_ips:
            del self.request_counts[ip]
        self._limits.clear()
        self._last_cleanup = now

    def _check_rate_limit(self, client_ip: str) -> int:
        """0 if client_ip may make a request now (and counts it), else the whole seconds
        until its window has room again: when the request that fills its limit leaves the
        window (refused requests aren't counted, so waiting that long always succeeds)."""
        now = time.time()
        window_start = now - 60

        # Periodically clean up all stale entries to prevent memory growth
        if now - self._last_cleanup > self._cleanup_interval:
            self._cleanup_stale_entries(now, window_start)

        # Clean old entries for current IP
        self.request_counts[client_ip] = [
            t for t in self.request_counts[client_ip] if t > window_start
        ]

        timestamps = self.request_counts[client_ip]
        limit = self._limit_for(client_ip)
        if len(timestamps) >= limit:
            if limit <= 0:  # no request is ever allowed (API key only): the window never has room
                return 60
            return max(1, math.ceil(timestamps[-limit] + 60 - now))

        timestamps.append(now)
        return 0

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        client_ip = self._get_client_ip(request)
        platform = request.method == "POST" and self._limit_for(client_ip) != self.requests_per_minute
        request.state.caller = client_ip, platform

        # Health checks, and every method but POST: only a POST carries an MCP message
        # (a GET /mcp is answered 405, a DELETE ends no session in stateless mode)
        if request.url.path == "/health" or request.method != "POST":
            return await call_next(request)

        # Authenticated requests bypass rate limit
        if self._is_authenticated(request):
            return await call_next(request)

        wait = self._check_rate_limit(client_ip)
        if wait:
            usage_stats.usage.refused(client_ip, platform)
            # Log rate limit hits for debugging
            logger.warning(f"Rate limit exceeded for {client_ip}: {len(self.request_counts[client_ip])} requests in last minute")
            return StarletteJSONResponse(
                status_code=429,
                content={
                    "error": "Rate limit exceeded",
                    "message": f"Limit: {self._limit_for(client_ip)}/minute. Use API key to bypass.",
                    "retry_after": wait
                },
                headers={"Retry-After": str(wait)}
            )

        return await call_next(request)


# =============================================================================
# CUSTOM ROUTES
# =============================================================================

@mcp.custom_route("/health", methods=["GET"])  # type: ignore[untyped-decorator]  # the SDK leaves it unannotated
async def health_check(request: Request) -> Response:
    """Health check endpoint with stats and indexing progress."""
    from starlette.responses import JSONResponse

    # Get FRESH stats directly from Meilisearch (don't use cache for health checks)
    total_docs = 0
    has_pending_tasks = False
    framework_count = 0
    meilisearch_state = "connected"

    if meili_index and meili_client:
        try:
            # Not meili_index: the client keeps one headers dict per index object, and a
            # GET drops its Content-Type, so a GET on the object the searches share can
            # send a concurrent search without one (missing_content_type, a failed search)
            stats = meili_client.index(INDEX_NAME).get_stats()
            total_docs = getattr(stats, 'number_of_documents', 0)

            # Detect indexing: stats.is_indexing (during batch) OR recent indexing task (between batches)
            is_actively_indexing = getattr(stats, 'is_indexing', False)
            has_recent_indexing = False

            try:
                from datetime import datetime, timezone
                # Only the live index's tasks: a rebuild's adds go to apple-docs-build
                # while the live index serves every search, and the indexer writes
                # apple-docs-meta on every start. A swap moves the build's tasks to the
                # live index, so the window after a swap still shows as indexing.
                tasks = meili_client.get_tasks({
                    "types": ["documentAdditionOrUpdate"],
                    "indexUids": [INDEX_NAME],
                    "limit": 1
                })
                if tasks.results:
                    task = tasks.results[0]
                    if task.status in ["enqueued", "processing"]:
                        has_recent_indexing = True
                    elif task.status == "succeeded" and task.finished_at:
                        # finished_at is already a datetime object from the library
                        finished = task.finished_at
                        if finished.tzinfo is None:
                            finished = finished.replace(tzinfo=timezone.utc)
                        age = (datetime.now(timezone.utc) - finished).total_seconds()
                        has_recent_indexing = age < 210  # Task finished within 3.5 min
            except Exception:
                pass  # Fall back to is_actively_indexing only

            has_pending_tasks = is_actively_indexing or has_recent_indexing

            # Get unique framework count from fresh facet query (bypass cache)
            try:
                results = meili_index.search("", {"facets": ["framework"], "limit": 0})
                facets = results.get("facetDistribution", {}).get("framework", {})
                framework_count = len(facets)
            except Exception:
                framework_count = 0
        except meilisearch.errors.MeilisearchApiError as e:
            if e.code == "index_not_found":
                # It answers without the index (a fresh volume before its first build is
                # swapped in): degraded, 0 documents
                logger.warning(f"Failed to get Meilisearch stats: {e}")
            else:
                # An error response (5xx, a rejected key) is no answer to rely on
                logger.warning(f"Meilisearch answers with an error: {e}")
                meilisearch_state = "error"
        except (meilisearch.errors.MeilisearchCommunicationError,
                meilisearch.errors.MeilisearchTimeoutError,
                requests.RequestException) as e:
            # Not answering: down, restarting, too slow, or a connection cut mid-response
            # (a bare requests error, which the client doesn't wrap)
            logger.warning(f"Meilisearch isn't answering: {e}")
            meilisearch_state = "unreachable"
        except Exception as e:
            logger.warning(f"Failed to get Meilisearch stats: {e}")

    # Get index metadata (not from a Meilisearch that isn't answering: it would wait out
    # its own timeout again, past the container healthcheck's)
    metadata = get_index_metadata() if meilisearch_state == "connected" else None

    # Determine status based on state
    if not meili_index or meilisearch_state != "connected":
        status = "unhealthy"
    elif has_pending_tasks:
        status = "indexing"
    elif total_docs < MINIMUM_EXPECTED_DOCS:
        status = "degraded"
    else:
        status = "healthy"

    response_data = {
        "status": status,
        "service": "apple-docs-mcp",
        "version": SERVER_VERSION,
        "meilisearch": meilisearch_state if meili_index else "disconnected",
        "frameworks": framework_count,
        "documents": total_docs
    }

    # Add indexing progress if actively indexing
    if has_pending_tasks:
        response_data["is_indexing"] = True
        # Estimate progress based on expected full index size
        progress_pct = min(100, int(total_docs * 100 / EXPECTED_FULL_INDEX_SIZE))
        response_data["progress"] = f"{progress_pct}%"

    # Add timestamps
    # docs_updated: When documentation was last changed (from git, set at build time)
    if DOCS_UPDATED and DOCS_UPDATED != "unknown":
        response_data["docs_updated"] = DOCS_UPDATED

    # last_indexed: When Meilisearch indexing last completed (from metadata)
    if metadata and metadata.get("last_indexed"):
        response_data["last_indexed"] = metadata["last_indexed"]

    # last_index_full: When the last full rebuild was swapped in (from metadata)
    if metadata and metadata.get("last_index_full"):
        response_data["last_index_full"] = metadata["last_index_full"]

    # image_built: When Docker image was created (from BUILD_TIME env var)
    if BUILD_TIME and BUILD_TIME != "unknown":
        response_data["image_built"] = BUILD_TIME

    # Return appropriate HTTP status code
    http_status = 200 if status == "healthy" else 503
    return JSONResponse(response_data, status_code=http_status)  # Cors adds the CORS headers


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

def create_app() -> Starlette:
    """The server's ASGI app: the MCP endpoint at /mcp, /health and, with DASHBOARD_PASSWORD set, the
    usage page at /mcp/stats, behind the rate limiter and the Host check (main() serves it;
    tests drive it directly)."""
    platform_networks = load_platform_networks(PLATFORM_CIDRS, OPENAI_RANGES_FILE)
    logger.info(f"Rate limit: {RATE_LIMIT_REQUESTS}/min per address, {PLATFORM_RATE_LIMIT}/min for "
                f"{len(platform_networks)} platform networks (bypass with API key)")
    logger.info(f"Allowed hosts: {ALLOWED_HOSTS} (+ localhost)")

    app = mcp.streamable_http_app(
        streamable_http_path="/mcp",
        stateless_http=True,  # Stateless for HTTP scalability
        # The SDK's own Host check is off: HostGuard checks every route, /health included. Left
        # on, the SDK would assume host="127.0.0.1" and answer 421 to Host: xdocs.dev
        transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
    )
    usage_stats.usage.attach(app, mcp, password=DASHBOARD_PASSWORD, folder=LOG_PATH, version=SERVER_VERSION,
                             build=BUILD_TIME)
    # Starlette puts the last one added outermost. From the outside in: CORS (answers
    # preflights before anything counts them; its headers go on every reply), the Host
    # check (requests it refuses are never counted), the rate limiter, the GET 405
    app.add_middleware(NoGetStream, path="/mcp")
    app.add_middleware(
        RateLimitMiddleware,
        requests_per_minute=RATE_LIMIT_REQUESTS,
        api_key=MCP_API_KEY,
        platform_requests_per_minute=PLATFORM_RATE_LIMIT,
        platform_networks=tuple(platform_networks),
    )
    app.add_middleware(HostGuard, allowed_hosts=ALLOWED_HOSTS)
    app.add_middleware(Cors, paths=("/mcp", "/health"))
    return app


def main() -> None:
    """Main entry point."""
    import argparse
    import uvicorn

    parser = argparse.ArgumentParser(description="Apple Docs MCP Server")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", "-p", type=int, default=HTTP_PORT)
    args = parser.parse_args()

    logger.info(f"Apple Docs MCP Server v{SERVER_VERSION}")

    # Initialize Meilisearch
    if not init_meilisearch():
        logger.error("Meilisearch connection failed")

    logger.info(f"HTTP mode: http://0.0.0.0:{args.port}/mcp")
    app = create_app()

    # Run with uvicorn
    # limit_concurrency: max concurrent connections
    uvicorn.run(
        app,
        host=args.host,
        port=args.port,
        log_level="info",
        limit_concurrency=100,
    )


if __name__ == "__main__":
    main()
