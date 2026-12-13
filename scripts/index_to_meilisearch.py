#!/usr/bin/env python3
"""
Index Apple Developer Documentation to Meilisearch

This script reads all markdown files from the documentation directory,
processes them with metadata extraction and document chunking,
and indexes them into Meilisearch with incremental update support.

The live index keeps serving every search through every run: an incremental update adds
the new and changed files' documents first and deletes their old ones after (removed
files' documents too), and a rebuild builds a new index next to the live one and swaps it
in once it is complete. A rebuild starts only when the disk has room for the second index.
A due rebuild that fails, or is skipped for lack of disk, leaves the live index serving,
and the run updates it instead.
"""

import os
import re
import sys
import json
import shutil
import hashlib
import argparse
import posixpath
import unicodedata
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Set, Tuple
from urllib.parse import unquote
from datetime import datetime, timedelta, timezone
import time

import meilisearch
from meilisearch.errors import MeilisearchApiError, MeilisearchError, MeilisearchTimeoutError
from meilisearch.index import Index
from meilisearch.models.task import Task, TaskInfo
from rich.console import Console
from rich.markup import escape
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeRemainingColumn
from rich.table import Table
from dotenv import load_dotenv
from collections import defaultdict

# Add parent directory to path to import local modules
sys.path.append(str(Path(__file__).parent.parent))

# Plain names, as document_processor and the tests import them: the script's own directory is
# on sys.path whenever it runs, and one module name keeps each module loaded once
from metadata_extractor import MetadataExtractor, TYPE_KINDS
from document_processor import DocumentProcessor
from scripts.utilities.hash_utils import write_text_atomic

# Load environment variables
load_dotenv()

console = Console()

# Meilisearch fails a whole add task when one document id is longer than 511 bytes or
# has a character outside [A-Za-z0-9_-]: one bad id loses its entire batch.
MAX_DOCUMENT_ID_BYTES = 511
DOCUMENT_ID_PATTERN = re.compile(r'[A-Za-z0-9_-]+')

# A filterable value longer than 468 bytes (MAX_FACET_VALUE_LENGTH = 500 - 32) is stored cut
# to its first 468 bytes. A filter on the whole value never matches it: expand_result can't
# find the doc, and a filter delete of it "succeeds" while deleting nothing. A filter on
# those first 468 bytes does match it, so a filter delete of another file whose path is
# exactly those bytes would delete its docs too. Meilisearch measures the value after
# normalizing it (NFKD, lowercased), which for an ASCII path is just its byte length.
# Verified on v1.49 and v1.60.
MAX_FILTER_VALUE_BYTES = 468

# How long to wait for one Meilisearch task. A task that takes longer aborts the run like a
# failed one (nothing saved, so the next run indexes the same files again).
TASK_TIMEOUT_MS = 10 * 60 * 1000

# Version of the documents the indexer builds from a file (document_processor,
# metadata_extractor and the fields set here). Bump it whenever that output changes: an
# incremental run re-sends only the files whose content changed, so the next start that
# finds another version in the hash file rebuilds the whole index.
# 2: sha1(file_path) document ids, one id per chunk, oversized blocks split wherever they
#    come; kind, platforms, url, api_name and overview from the page's own lines
# 3: deprecated and deprecation (metadata_extractor)
# 4: a page without a "# " title takes its front matter's title, else its first heading,
#    else its file name, never an empty title (metadata_extractor extract_title); an
#    overview is never cut inside a link (cut_overview)
# 5: an overview after the title skips any leading quote, not only Apple's deprecation
#    summary (the HIG's "> **Updated …:**" banner was 108 pages' summary);
#    api_name_unprefixed, a type's name without its prefix (metadata_extractor
#    extract_unprefixed_name), filterable
# 6: imp on every document, the importance of its page (the pages that link to it: LinkGraph),
#    sortable and the last ranking rule;
#    inherited, whether the page is a package's copy of an inherited symbol (metadata_extractor);
#    availability, the page's Availability list as one line (metadata_extractor
#    extract_availability); chunk_index filterable (list_frameworks counts the pages by it);
#    linked_by on the pages other frameworks link to, filterable (LinkGraph.linked_by);
#    a page without an Availability list takes its framework module page's platforms, else
#    none, not the ones its text names (metadata_extractor extract_platforms); a page whose
#    Swift or DriverKit entry is deprecated is deprecated (extract_deprecated)
PROCESSOR_VERSION = 7

# The hash file is a flat map of file path -> content hash plus this one key, which no
# .md path can be: the processor version and the createdAt of the live index the hashes
# belong to. A rebuild swaps in a new index with a new createdAt, so a hash file saved for
# another index (a rebuild that stopped after its swap, a replaced volume) never matches.
# It also records a rebuild that failed and is still due ("rebuild_due"). Older indexers
# read the file as a flat map and keep this key on their incremental saves, so their runs
# are detected from the live index's settings instead (INDEX_GEN_ATTRIBUTE).
INDEX_STATE_KEY = "__index__"

# The hash an update records for each file it is about to send, saved before its first
# add: a run that stops after an add (a failed delete or meta write, a timeout, a killed
# container) saves no hashes, and the hash file must still list every file whose documents
# may be in the live index. No content hash equals it, so the next run sends the file
# again, or deletes its documents if it was removed since (a new file would otherwise have
# no entry, and its documents would stay in search until the next rebuild).
PENDING_HASH = "pending"

# The run that indexed a document. Every run of this indexer leaves it filterable on the
# live index; every start of an older indexer (before add-then-sweep: a rollback) resets
# the filterable attributes without it, and its incremental runs only add, leaving
# documents behind that no update deletes (e.g. the old chunks of a file that shrank).
# So a live index where it isn't filterable is rebuilt.
INDEX_GEN_ATTRIBUTE = 'index_gen'

# A rebuild builds "<index>-build" next to the live index and swaps it in when complete
BUILD_INDEX_SUFFIX = "-build"

# Weekly safety-net rebuild, counted from the live index's createdAt (UTC). 6.5 days, so
# the deploy after the Tue/Fri scrape a week later is never a few hours short of it.
REBUILD_AFTER = timedelta(days=6.5)

# An update that changes more than this fraction of the files rebuilds instead
REBUILD_CHANGED_FRACTION = 0.25

# A new index must hold at least this fraction of the files to be swapped in (catches
# indexing failures). Without DOC_FILE_COUNT (local builds), the image's files must also
# be at least this fraction of the live index's documents.
MIN_INDEXED_FRACTION = 0.9

# file_path values per filter delete (5,000 values took 1.6 s on v1.49)
MAX_FILTER_VALUES = 2000

# Meilisearch's database directory, where a rebuild writes its second index. It runs with
# --db-path /data/meilisearch (mcp-server/docker/supervisord.conf), and the image sets
# MEILI_DB_PATH to the same; outside the image (no such directory) the disk isn't checked.
DEFAULT_MEILI_DB_PATH = "/data/meilisearch"

# A rebuild holds two indexes on disk until its swap: the build takes about what the live
# index takes (measured on v1.49: 0.99-1.02x; a v1.60 build 1.00x a v1.49 one: 6.0 GiB on
# disk for the full corpus in 2026-12, which /stats' usedDatabaseSize reports as ~3.7 GiB).
# Meilisearch writes through mmap, so a disk that fills kills it (SIGBUS), and it can't
# start again while the unfinished build index keeps the disk full: search would stay
# down until someone freed disk by hand. So a
# rebuild over a live index starts only with BUILD_DISK_FACTOR x the database's size on
# disk + BUILD_DISK_MARGIN free, and stops (deleting its build index) when free space
# falls under BUILD_DISK_FLOOR between two batches (e.g. something else filling the disk).
# The update applied in place of a failed rebuild stops at the same floor.
BUILD_DISK_FACTOR = 1.2
BUILD_DISK_MARGIN = 1024 ** 3
BUILD_DISK_FLOOR = 1024 ** 3

# After a request failed mid-rebuild, how long to wait for Meilisearch to answer again
# before deleting the build index and updating the live index: when it crashed or was
# OOM-killed, supervisord restarts it within a second, and it then reopens its database
MEILISEARCH_RECOVERY_SECONDS = 120

# Documents per fetch when listing the documents an older indexer left (see update) and when
# reading the live documents' derived fields (see drifted_files)
DOCUMENT_FETCH_LIMIT = 10000

# The importance of a page: imp = link_x * 1000 + min(link_n, 999), where link_x is the number
# of other frameworks whose pages link to it and link_n the number of pages that do (not its
# parent's). Every document of a page carries it (0 for a page nothing links to). It is the
# last ranking rule, so it orders only the pages that tie on every other rule: the same-name
# pages (388 'init(from:)' pages), which Meilisearch then lists the most linked first within
# the window the server ranks from. Placed before 'exactness' it decides which pages enter
# that window, and a one-word title whose page few pages link to (isSecret, update,
# App Store) fell out of the top 10.
# Every run that reads the files (hash_files) builds the graph of all of them, so a file an
# update sends gets the imp of the current links, a new page's included (without it, a new
# page would rank last among its equals until the next rebuild). An update sends only new
# and changed files, and a new page may have linked to a page it doesn't send: after the 6,221
# files two scrapes changed, the link_x of 81 unchanged pages and the link_n of 389 differed.
# Every update compares the live documents' imp with the graph's and sends those files again
# (drifted_files), so imp is exact after each one.
IMPORTANCE_ATTRIBUTE = 'imp'

# The framework values (the framework field) of the pages in other frameworks that link to a
# page, as a list on every document of it (LinkGraph.linked_by), filterable: the server brings
# in a page a named framework links to even though it is outside the framework. Values, not
# link_x's units: a Swift Package Index package is one unit ('SPI/swift-log') and has one value
# per module ('swift-log/Logging'). 35,005 pairs on 18,410 pages of the 2026-12-11 docs (0.6 MB).
LINKED_BY_ATTRIBUTE = 'linked_by'

ANCESTORS_ATTRIBUTE = 'ancestors'
RELATIONSHIPS_HEADING = 'Relationships'
INHERITS_HEADING = 'Inherits From'
CONFORMS_HEADING = 'Conforms To'

# The links the server turns into expand_result hints (apple_docs_mcp.py: LOCAL_LINK_RE,
# URL_SCHEME_RE, DISAMBIGUATION_SUFFIX_RE, link_hints): the graph resolves a link as it does,
# so a page's importance counts the pages the server's reader can reach it from
LOCAL_LINK_RE = re.compile(r'\[((?:[^\[\]]|\[(?:[^\[\]]|\[[^\[\]]*\])*\])*)\]\(([^)\s]+?\.md)(#[^)\s]*)?\)')
URL_SCHEME_RE = re.compile(r'[A-Za-z][A-Za-z0-9+.-]*://')
DISAMBIGUATION_SUFFIX_RE = re.compile(r"^([^/-]+)-([a-z0-9]{4,6})\.md$")

# The top-level directories whose pages are grouped in packages or roots, each of which counts
# as one framework for link_x: SPI/<package>, Swift-Org/<root>
GROUPED_DIRECTORIES = ('SPI', 'Swift-Org')

# Applied to the build index before its documents, and to the live index only where they
# differ from its current settings: a settings update queues a task (even one that
# changes nothing), and while it runs /health reports the live index as indexing
INDEX_SETTINGS: Dict[str, Any] = {
    'filterableAttributes': [
        'framework',
        'platforms',
        'kind',
        'file_path',
        'api_name',
        'api_name_unprefixed',  # a type's name without its prefix (the server's name lookup)
        'is_chunk',
        'chunk_index',  # 0 for a page's first document: list_frameworks counts pages by it
        LINKED_BY_ATTRIBUTE,  # the frameworks whose pages link to a page
        INDEX_GEN_ATTRIBUTE,  # old documents are deleted by it
    ],
    'sortableAttributes': [
        'last_modified',
        'file_size',
        IMPORTANCE_ATTRIBUTE,  # the last ranking rule
    ],
    # Searchable attributes with priority
    # NOTE: content_cleaned was removed to reduce document size
    'searchableAttributes': [
        'title',
        'api_name',
        'overview',
        'content'
    ],
    # Meilisearch's default rules, then the importance of a page (IMPORTANCE_ATTRIBUTE)
    'rankingRules': ['words', 'typo', 'proximity', 'attributeRank', 'sort', 'wordPosition', 'exactness',
                     f'{IMPORTANCE_ATTRIBUTE}:desc'],
    # Show all frameworks in facets
    'faceting': {
        'maxValuesPerFacet': 5000  # Every framework value (462 on 2026-10-26): list_frameworks and the no-results message read the full list
    },
}

# Settings Meilisearch keeps as sets (it returns them in another order)
UNORDERED_SETTINGS = {'filterableAttributes', 'sortableAttributes'}

# The settings that name document fields Meilisearch indexes: one of their attributes the
# live index lacks (a new indexer's field, e.g. api_name_unprefixed in PROCESSOR_VERSION 5)
# is a rebuild by swap (missing_index_attributes), never a settings task on the live index,
# which would re-index every document in place while it serves
INDEXED_ATTRIBUTE_SETTINGS = ('filterableAttributes', 'sortableAttributes', 'searchableAttributes')

# The settings whose change makes Meilisearch re-index every document of an index (the
# attributes above, and the ranking rules): the update that follows a failed rebuild leaves
# them as they are (see apply_settings_if_changed)
REINDEXING_SETTINGS = INDEXED_ATTRIBUTE_SETTINGS + ('rankingRules',)


class TaskFailedError(Exception):
    """A Meilisearch task failed, was canceled or didn't finish in time"""


class CheckFailedError(Exception):
    """A safety check stopped the run before it swapped or deleted anything"""


class BuildFailedError(Exception):
    """A rebuild failed before its swap: the live index and the hash file are as they were"""


class RebuildFailedError(Exception):
    """A due rebuild failed before its swap, and the live index was updated in place instead"""


def filter_key(value: str) -> str:
    """
    A filterable string as Meilisearch compares it: trimmed, NFKD-normalized and
    lowercased (verified on v1.49 and v1.60). Two file paths with the same key are the
    same value to a filter, so a delete of one deletes the other's documents too.
    """
    return unicodedata.normalize('NFKD', value.strip()).lower()


def filter_value_bytes(value: str) -> int:
    """
    Length of a filterable string as Meilisearch's 468-byte limit counts it.

    Raises:
        UnicodeEncodeError: The value isn't valid UTF-8 text (e.g. a file name with
            invalid bytes, which Linux allows)
    """
    return len(filter_key(value).encode('utf-8'))


def quote_filter_value(value: str) -> str:
    """
    A string as a quoted filter value. Backslashes are escaped first: Meilisearch
    unescapes the value (JSON/C-style escapes), so a bare backslash either fails the whole
    filter (an unknown escape such as '\\s', or one just before the closing quote) or
    changes the value ('\\n' becomes a newline). The '\\s' failure was verified on v1.49
    and v1.60.
    """
    return '"' + value.replace('\\', '\\\\').replace('"', '\\"') + '"'


def settings_to_update(current: Dict[str, Any], desired: Dict[str, Any]) -> Dict[str, Any]:
    """The desired settings that differ from the index's current ones"""
    changes: Dict[str, Any] = {}
    for name, value in desired.items():
        have = current.get(name)
        if isinstance(value, dict):
            # Meilisearch adds keys of its own (e.g. faceting.sortFacetValuesBy)
            same = isinstance(have, dict) and all(have.get(k) == v for k, v in value.items())
        elif name in UNORDERED_SETTINGS:
            same = (isinstance(have, list) and all(isinstance(item, str) for item in have)
                    and len(have) == len(value) and set(have) == set(value))
        else:
            same = have == value
        if not same:
            changes[name] = value
    return changes


def listed_attributes(current: Dict[str, Any], name: str) -> Set[str]:
    """The attributes of one of an index's current settings (name: 'filterableAttributes').
    Meilisearch lists a filterable setting with features as {"attributePatterns": [...]}."""
    have: Set[str] = set()
    for item in current.get(name) or []:
        if isinstance(item, str):
            have.add(item)
        elif isinstance(item, dict):
            have.update(str(pattern) for pattern in item.get('attributePatterns') or [])
    return have


def lists_attribute(current: Dict[str, Any], attribute: str) -> bool:
    """Whether an index's current settings list an attribute in each of the settings
    INDEX_SETTINGS names it in"""
    return all(attribute in (have := listed_attributes(current, name)) or '*' in have
               for name in INDEXED_ATTRIBUTE_SETTINGS if attribute in INDEX_SETTINGS[name])


def missing_index_attributes(current: Dict[str, Any]) -> List[str]:
    """The attributes INDEX_SETTINGS' INDEXED_ATTRIBUTE_SETTINGS name that an index's current
    settings lack ('api_name_unprefixed (filterableAttributes)'). A '*' holds every attribute."""
    missing: List[str] = []
    for name in INDEXED_ATTRIBUTE_SETTINGS:
        have = listed_attributes(current, name)
        if '*' not in have:
            missing += [f"{attribute} ({name})" for attribute in INDEX_SETTINGS[name] if attribute not in have]
    return missing


def expected_file_count() -> Optional[int]:
    """
    The .md count of the checkout the image was built from (DOC_FILE_COUNT, set by
    docker-build), or None when it isn't set (local builds leave it empty).

    Raises:
        CheckFailedError: It isn't a number
    """
    raw = os.getenv("DOC_FILE_COUNT", "").strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        raise CheckFailedError(f"DOC_FILE_COUNT is {raw!r}, not a number") from None


def meilisearch_db_path() -> Optional[Path]:
    """
    Meilisearch's database directory when this indexer runs beside it (in the image), or
    None when there is no such directory here (a Meilisearch on another host or volume,
    whose disk this indexer can't measure).
    """
    path = Path(os.getenv("MEILI_DB_PATH") or DEFAULT_MEILI_DB_PATH)
    return path if path.is_dir() else None


def size_on_disk(path: Path) -> int:
    """
    Bytes the files under path take on disk: their allocated blocks, since each index's
    LMDB data.mdb is a sparse file as large as its map (2 TiB on v1.49 and v1.60).
    """
    total = 0
    for root, _dirs, names in os.walk(path):
        for name in names:
            try:
                total += os.lstat(os.path.join(root, name)).st_blocks * 512
            except OSError:
                pass  # removed while walking (a finished task's update file)
    return total


def free_disk_bytes(path: Path) -> int:
    """Free bytes on the filesystem that holds path"""
    return shutil.disk_usage(path).free


def gib(size: float) -> str:
    """A byte count in GiB, for the log"""
    return f"{size / 1024 ** 3:.1f} GiB"


def parse_meilisearch_time(value: str) -> datetime:
    """A Meilisearch timestamp (RFC 3339 in UTC, e.g. createdAt) as an aware datetime"""
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def printable_path(path: Path) -> str:
    """
    A path as text any UTF-8 stdout can write: bytes of a file name that aren't valid
    UTF-8 (Linux allows them) show as escapes.
    """
    return os.fsencode(path).decode('utf-8', 'backslashreplace')


def find_invalid_document(documents: List[Dict[str, Any]]) -> Optional[str]:
    """
    Check a file's documents before they are sent.

    Returns why Meilisearch would reject one of them (failing its whole batch) or could
    never filter it by file_path, or None when all are valid.
    """
    for doc in documents:
        doc_id = doc.get('id')
        if not isinstance(doc_id, str) or not DOCUMENT_ID_PATTERN.fullmatch(doc_id):
            return f"invalid document id {str(doc_id)[:100]!r} (allowed: A-Z a-z 0-9 _ -)"
        if len(doc_id.encode('utf-8')) > MAX_DOCUMENT_ID_BYTES:
            return f"document id is {len(doc_id.encode('utf-8'))} bytes (max {MAX_DOCUMENT_ID_BYTES})"
        file_path = doc.get('file_path')
        if not isinstance(file_path, str) or not file_path:
            return "document has no file_path"
        try:
            path_bytes = filter_value_bytes(file_path)
        except UnicodeEncodeError:
            # Meilisearch can't parse it (a lone surrogate in the JSON) and fails the whole
            # batch. Verified on v1.49 and v1.60.
            return "file name is not valid UTF-8"
        if path_bytes > MAX_FILTER_VALUE_BYTES:
            return (f"file_path is {path_bytes} bytes as Meilisearch filters it "
                    f"(max {MAX_FILTER_VALUE_BYTES})")
    return None


def without_disambiguation(path: str) -> str:
    """A page path without the DocC disambiguation suffix ending its file name
    ('…/text/init(_)-1a4oh.md' -> '…/text/init(_).md'), else path as it is: the page of the
    preferred overload, which Apple's links name by a suffixed path (the server's
    without_disambiguation)."""
    folder, slash, name = path.rpartition("/")
    match = DISAMBIGUATION_SUFFIX_RE.match(name)
    if match and (match.group(1).endswith(")") or any(char.isdigit() for char in match.group(2))):
        return f"{folder}{slash}{match.group(1)}.md"
    return path


def is_module_page(key: str) -> bool:
    """Whether a page is named after its own directory, directly in it ('Kernel/Kernel.md'):
    a framework's landing page. Every page of kind module is, and so are the ones that have no
    **Kind**: module line and no Framework role (visionOS)."""
    parts = key.split('/')
    return len(parts) == 2 and parts[1][:-len('.md')].lower() == parts[0].lower()


def framework_unit(key: str) -> str:
    """What counts as a page's framework for link_x: its top-level directory, or for a Swift
    Package Index package or a docs.swift.org root (GROUPED_DIRECTORIES) its directory and
    the next ('SPI/CareKit')."""
    parts = key.split('/')
    return '/'.join(parts[:2]) if parts[0] in GROUPED_DIRECTORIES and len(parts) > 2 else parts[0]


def relationship_links(text: str) -> Tuple[List[str], List[str]]:
    """The local links under Inherits From and Conforms To in a page's Relationships.
    A package's plain 'Swift.Decodable' or an absolute URL has no local destination."""
    inherits: List[str] = []
    conforms: List[str] = []
    heading = re.search(rf'^## {RELATIONSHIPS_HEADING}[ \t]*$', text, re.MULTILINE)
    if heading:
        sections = {INHERITS_HEADING: inherits, CONFORMS_HEADING: conforms}
        items = None
        for line in text[heading.end():].splitlines():
            if line.startswith('## '):
                break
            if line.startswith('### '):
                items = sections.get(line[4:].rstrip())
            elif items is not None and line.startswith('- '):
                match = LOCAL_LINK_RE.search(line)
                if match and not URL_SCHEME_RE.match(match.group(2)):
                    items.append(match.group(2))
    return inherits, conforms


def ancestor_tiers(key: str, links: Dict[str, Tuple[List[str], List[str]]]) -> List[List[str]]:
    """Resolved page keys in the order the server looks up members (ANCESTORS_ATTRIBUTE)."""
    seen = {key}

    def unseen(pages: Iterable[str]) -> List[str]:
        result = []
        for page in pages:
            if page not in seen:
                seen.add(page)
                result.append(page)
        return result

    levels = [[key]]
    while parents := unseen(parent for page in levels[-1] if page in links for parent in links[page][0]):
        levels.append(parents)
    protocols = unseen(proto for level in levels for page in level if page in links for proto in links[page][1])
    for proto in protocols:
        if proto in links:
            protocols.extend(unseen(links[proto][0]))
    if protocols:
        levels.append(protocols)
    return [[page[:-3] for page in level] for level in levels[1:]]


class LinkGraph:
    """
    The links between the docs' pages, and from them the importance of each (imp).

    Pages are added one at a time, with their text, in any order (add), and importance and
    linked_by read the result. Only what they need is kept, not the links.

    Args:
        keys: The path of every page, relative to the docs directory ('UIKit/uiview.md'),
            whether or not it is added: a link leads only to a page in this list
        framework_of: A page's framework value, as its documents hold it, from its path and
            text; by default its unit
    """

    def __init__(self, keys: Iterable[str], framework_of: Optional[Callable[[str, str], str]] = None) -> None:
        self.keys = list(keys)
        self.framework_of = framework_of or (lambda key, text: framework_unit(key))
        self.number = {key: number for number, key in enumerate(self.keys)}
        # The framework directory by its lowercased name: links lowercase the framework of a
        # page in another one (../swift/equatable.md)
        self.directories = {key.split('/', 1)[0].lower(): key.split('/', 1)[0] for key in self.keys if '/' in key}
        units: Dict[str, int] = {}
        self.unit_of = [units.setdefault(framework_unit(key), len(units)) for key in self.keys]
        self.unit_count = len(units)
        # Per page: how many pages link to it (not its parent), and which frameworks do, as
        # page number * unit_count + the number of each other framework
        self.linked_from = [0] * len(self.keys)
        self.framework_links: Set[int] = set()
        # Per page: the framework values of the pages in other units that link to it
        self.linking_values: Dict[int, Set[str]] = defaultdict(set)

    def local_page(self, candidate: str) -> Optional[str]:
        """The page a link candidate (a normalized path, documentation/<framework>/...) names,
        with its framework directory in its case on disk, when it is one of the pages (the
        server's local_page)"""
        parts = candidate.split("/")
        if len(parts) < 3 or parts[0] != "documentation":
            return None
        parts[1] = self.directories.get(parts[1].lower(), parts[1])
        page = "/".join(parts[1:])
        return page if page in self.number else None

    def resolve(self, dest: str, key: str) -> Optional[str]:
        """
        The page a link to dest in the page key leads to, or None. A destination, percent-encoded
        or not, is relative to the page's framework directory (the legacy base) or to the page
        itself, and both are tried: a bare destination against the legacy base first, one
        starting with '../' against the page first, and one starting with './' only against
        the page. A suffixed path with no page falls back to the page of its group, which is
        where Apple's preferred overload is (the server's link_hints).
        """
        parts = f"documentation/{key}".split("/")
        target = unquote(dest)
        candidates = [posixpath.normpath(posixpath.join("/".join(parts[:-1]), target))]
        if len(parts) > 2 and not dest.startswith("./"):
            legacy = posixpath.normpath(f"documentation/{parts[1]}/{target}")
            candidates.insert(1 if dest.startswith("../") else 0, legacy)
        for candidate in candidates:
            page = self.local_page(candidate)
            if page:
                return page
        for candidate in candidates:
            unsuffixed = without_disambiguation(candidate)
            page = self.local_page(unsuffixed) if unsuffixed != candidate else None
            if page:
                return page
        return None

    def add(self, key: str, text: str) -> None:
        """Count the links of the page key (its text) to other pages, each page once"""
        unit = self.unit_of[self.number[key]]
        targets: Set[str] = set()
        seen: Set[str] = set()
        for match in LOCAL_LINK_RE.finditer(text):
            dest = match.group(2)
            if dest in seen or URL_SCHEME_RE.match(dest):
                continue
            seen.add(dest)
            page = self.resolve(dest, key)
            if page and page != key:
                targets.add(page)
        value: Optional[str] = None
        for page in targets:
            number = self.number[page]
            if key != page.rpartition('/')[0] + '.md':
                self.linked_from[number] += 1
            if self.unit_of[number] != unit:
                self.framework_links.add(number * self.unit_count + unit)
                if value is None:
                    value = self.framework_of(key, text)
                self.linking_values[number].add(value)

    def importance(self) -> Dict[str, int]:
        """The imp of each page that a page links to (every other page has none: 0)"""
        frameworks: Dict[int, int] = defaultdict(int)
        for pair in self.framework_links:
            frameworks[pair // self.unit_count] += 1
        linked = {number for number, count in enumerate(self.linked_from) if count}
        return {self.keys[number]: frameworks[number] * 1000 + min(self.linked_from[number], 999)
                for number in set(frameworks) | linked}

    def linked_by(self) -> Dict[str, List[str]]:
        """
        The framework values of the pages in other frameworks that link to each page that
        any does (linked_by), sorted. A top-level page of a framework (directly in its
        directory) also has those of the top-level pages of its name, case and arguments
        aside: the 'predicate' struct and the 'predicate(_)' macro are one name to a reader,
        and only the struct is linked.
        """
        by_name: Dict[Tuple[str, str], Set[str]] = defaultdict(set)
        names: Dict[int, Tuple[str, str]] = {}
        for number, key in enumerate(self.keys):
            if key.count('/') == framework_unit(key).count('/') + 1:
                directory, _, name = key.rpartition('/')
                names[number] = (directory.lower(), re.sub(r'\(.*$', '', name[:-len('.md')]).lower())
        for number, values in self.linking_values.items():
            if number in names:
                by_name[names[number]] |= values
        found = {number: set(values) for number, values in self.linking_values.items()}
        for number, group in names.items():
            if group in by_name:
                found.setdefault(number, set()).update(by_name[group])
        return {self.keys[number]: sorted(values) for number, values in found.items()}


class MeilisearchIndexer:
    """Handles indexing of Apple documentation to Meilisearch"""
    
    def __init__(self,
                 meilisearch_url: str,
                 api_key: str,
                 docs_path: str = "../documentation",
                 index_name: str = "apple-docs",
                 batch_size: int = 10000,  # 10K is fastest; needs 3GB+ memory with exp flag
                 hash_file: str = "../.hashes/meilisearch_hashes.json"):
        """
        Initialize the indexer
        
        Args:
            meilisearch_url: URL of Meilisearch instance
            api_key: Master key or API key for Meilisearch
            docs_path: Path to documentation directory
            index_name: Name of the Meilisearch index
            batch_size: Number of documents to upload in each batch
            hash_file: Path to store file hashes for incremental updates
        """
        self.client = meilisearch.Client(meilisearch_url, api_key)
        self.docs_path = Path(docs_path).resolve()
        self.index_name = index_name
        self.build_index_name = f"{index_name}{BUILD_INDEX_SUFFIX}"
        self.batch_size = batch_size
        self.hash_file = Path(hash_file)
        
        self.metadata_extractor = MetadataExtractor()
        self.document_processor = DocumentProcessor()
        
        # Stamped on every document this run sends (index_gen), so the documents a file
        # had before this run can be deleted by filter after its new ones are added
        self.index_gen = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")

        # What the last hash_files made of all the files, for the fields a document gets from
        # the other pages: the importance of each page that other pages link to (imp), the
        # framework values of the pages that link to each page in other frameworks
        # (LINKED_BY_ATTRIBUTE), the platforms of each framework's module page by lowercased
        # framework, and the framework (lowercased) of each page without an Availability list,
        # which takes them (MetadataExtractor.extract_platforms)
        self.importance: Dict[str, int] = {}
        self.linked_by: Dict[str, List[str]] = {}
        self.module_platforms: Dict[str, List[str]] = {}
        self.inheriting: Dict[str, str] = {}
        self.ancestors: Dict[str, List[List[str]]] = {}

        # Meilisearch's database directory while a rebuild over a live index is building
        # (its free space is checked between batches), else None
        self.build_db_path: Optional[Path] = None

        # Statistics ("errors" and "invalid" count files left out of the index)
        self.stats = {
            "total_files": 0,
            "processed": 0,
            "skipped": 0,
            "removed": 0,
            "errors": 0,
            "invalid": 0,
            "chunks_created": 0,
            "documents_deleted": 0,
            "start_time": time.time()
        }
        
    def now(self) -> datetime:
        """The current time, timezone-aware in UTC"""
        return datetime.now(timezone.utc)

    def load_hashes(self) -> Tuple[Dict[str, str], Dict[str, Any]]:
        """
        Load the stored file hashes and the state of the index they belong to
        (INDEX_STATE_KEY). A hash file an older indexer saved has no state.
        """
        if self.hash_file.exists():
            try:
                data = json.loads(self.hash_file.read_text(encoding='utf-8'))
                if not isinstance(data, dict):
                    raise ValueError("not a JSON object")
            except (OSError, ValueError) as e:
                console.print(f"[yellow]Warning: Could not load hash file: {escape(str(e))}[/yellow]")
                return {}, {}
            state = data.pop(INDEX_STATE_KEY, None)
            hashes = {path: value for path, value in data.items() if isinstance(value, str)}
            return hashes, state if isinstance(state, dict) else {}
        return {}, {}
    
    def save_hashes(self, hashes: Dict[str, str], created_at: str,
                    still_due: Optional[Dict[str, Any]] = None, log: bool = True) -> None:
        """
        Save file hashes for next run, bound to the live index's createdAt.

        Args:
            still_due: After a rebuild that failed, the state that keeps it due:
                "rebuild_due" (why), and the "processor_version" of the documents the
                update left as they were (the recorded one, not PROCESSOR_VERSION)
            log: Print the save (not for the one an update makes before it changes anything)

        Written whole or not at all, so a failed write leaves the previous hashes as they
        were. Raises OSError, which fails the run.
        """
        state: Dict[str, Any] = {"processor_version": PROCESSOR_VERSION, "created_at": created_at,
                                 **(still_due or {})}
        self.hash_file.parent.mkdir(parents=True, exist_ok=True)
        write_text_atomic(self.hash_file, json.dumps({INDEX_STATE_KEY: state, **hashes}, indent=2))
        if log:
            console.print(f"\n💾 Saved {len(hashes)} file hashes")
    
    def read_page(self, file_path: Path) -> Tuple[str, str]:
        """A file's SHA-256 hash and its text (read once, for both)"""
        data = file_path.read_bytes()
        return hashlib.sha256(data).hexdigest(), data.decode('utf-8', errors='replace')
    
    def discover_markdown_files(self) -> List[Path]:
        """
        Find all markdown files in documentation directory.

        Uses sorted() to ensure deterministic ordering across runs,
        which helps with incremental indexing and debugging.
        """
        # Note: We convert to list because we need len() for progress tracking
        # and iterate twice (once for framework counts, once for processing).
        # For 334K files, this uses ~35MB of memory which is acceptable.
        # The actual file contents are streamed one at a time during processing.
        return sorted(self.docs_path.rglob("*.md"))
    
    def wait_for_task(self, task_info: TaskInfo, action: str) -> Task:
        """
        Wait for a Meilisearch task and check its outcome.

        The client's wait_for_task returns failed and canceled tasks without raising, so
        every task the indexer enqueues goes through here.

        Raises:
            TaskFailedError: The task didn't succeed within TASK_TIMEOUT_MS
        """
        try:
            task = self.client.wait_for_task(task_info.task_uid, timeout_in_ms=TASK_TIMEOUT_MS)
        except MeilisearchTimeoutError as e:
            raise TaskFailedError(
                f"{action}: task {task_info.task_uid} didn't finish within {TASK_TIMEOUT_MS // 1000} s"
            ) from e
        if task.status != "succeeded":
            error = task.error or {}
            # The message can quote a whole document (e.g. missing_document_id)
            message = str(error.get('message', ''))[:300]
            raise TaskFailedError(
                f"{action}: task {task.uid} {task.status}"
                + (f" ({error.get('code')}: {message})" if error else "")
            )
        return task

    def get_index(self, uid: str) -> Optional[Dict[str, Any]]:
        """The index (uid, createdAt, …), or None when it doesn't exist (other errors are raised)"""
        try:
            index: Dict[str, Any] = self.client.get_raw_index(uid)
            return index
        except MeilisearchApiError as e:
            if e.code == "index_not_found":
                return None
            raise

    def index_exists(self, uid: str) -> bool:
        """Whether the index exists (other errors are raised)"""
        return self.get_index(uid) is not None

    def document_count(self, uid: str) -> int:
        """Number of documents in the index"""
        return int(self.client.index(uid).get_stats().number_of_documents)

    def relative_key(self, file_path: Path) -> str:
        """A file's key in the hash file: its path relative to the docs dir"""
        return str(file_path.relative_to(self.docs_path))

    def file_path_value(self, key: str) -> str:
        """
        The file_path its documents carry, built the same way they are
        (normalize_file_path): hash keys lack the documentation/ prefix, so a filter on
        a hash key deletes nothing
        """
        value: str = self.metadata_extractor.normalize_file_path(str(self.docs_path / key))
        return value

    def check_image(self, file_count: int, live_docs: int) -> None:
        """
        Check that the image holds every doc of the checkout it was built from, before
        anything is written: a truncated image must neither be swapped in nor have its
        missing files' documents deleted.

        Raises:
            CheckFailedError: The image is incomplete
        """
        expected = expected_file_count()
        if expected is not None:
            if file_count != expected:
                raise CheckFailedError(
                    f"the image holds {file_count:,} .md files, but its build counted {expected:,} "
                    f"(DOC_FILE_COUNT): the image is incomplete. Nothing was swapped, added or "
                    f"deleted; the live index keeps serving"
                )
            console.print(f"✓ Image complete: {file_count:,} .md files, as its build counted")
        elif live_docs and file_count < MIN_INDEXED_FRACTION * live_docs:
            # Local builds carry no DOC_FILE_COUNT: fall back to the live index's size
            raise CheckFailedError(
                f"{file_count:,} .md files for {live_docs:,} documents in the live index (under "
                f"{MIN_INDEXED_FRACTION:.0%}), and no DOC_FILE_COUNT to tell a removal from a "
                f"truncated image. Nothing was swapped, added or deleted; set DOC_FILE_COUNT to "
                f"the expected .md count to confirm"
            )

    def rebuild_reason(self, live: Optional[Dict[str, Any]], state: Dict[str, Any],
                       live_settings: Dict[str, Any]) -> Optional[str]:
        """
        Why the index must be rebuilt instead of updated, or None. The live index is never
        partial (every build is swapped in complete), so its state in the hash file says
        whether the stored hashes describe it, and its settings whether an older indexer
        has run on it since, or whether it lacks a field this indexer's settings name
        (missing_index_attributes).
        """
        if live is None:
            return f"no '{self.index_name}' index yet"
        recorded = state.get("processor_version")
        if recorded != PROCESSOR_VERSION:
            if recorded is None:
                return "the hash file records no processor version"
            return f"processor version {recorded} -> {PROCESSOR_VERSION}"
        created_at = live.get("createdAt")
        if state.get("created_at") != created_at:
            return (f"the hash file belongs to another index (createdAt {state.get('created_at')}, "
                    f"live index {created_at})")
        if state.get("rebuild_due"):
            return f"still due after a failed rebuild: {state['rebuild_due']}"
        if INDEX_GEN_ATTRIBUTE not in (live_settings.get('filterableAttributes') or []):
            return (f"an older indexer has run on the live index ({INDEX_GEN_ATTRIBUTE} isn't filterable), "
                    f"leaving documents no update deletes")
        missing = missing_index_attributes(live_settings)
        if missing:
            # A field its documents may not hold yet, and adding it in place re-indexes them all
            return f"the live index lacks {', '.join(missing)}"
        try:
            age = self.now() - parse_meilisearch_time(str(created_at))
        except ValueError:
            return f"the live index's createdAt {created_at!r} can't be read"
        if age >= REBUILD_AFTER:
            return f"weekly rebuild: the live index was built {age.total_seconds() / 86400:.1f} days ago"
        return None

    def check_disk_for_build(self) -> None:
        """
        Before a rebuild over a live index: the disk must have room for the second index
        (see BUILD_DISK_FACTOR). Not checked when Meilisearch's database isn't on this
        host (meilisearch_db_path).

        Raises:
            CheckFailedError: Too little free space; nothing has been built
        """
        db_path = meilisearch_db_path()
        if db_path is None:
            return
        used = size_on_disk(db_path)
        free = free_disk_bytes(db_path)
        need = int(used * BUILD_DISK_FACTOR) + BUILD_DISK_MARGIN
        if free < need:
            raise CheckFailedError(
                f"not enough disk for a second index: {gib(free)} free on {db_path}, and a rebuild "
                f"needs {gib(need)} ({BUILD_DISK_FACTOR}x the {gib(used)} the database takes, plus "
                f"{gib(BUILD_DISK_MARGIN)}). Nothing was built; the live index keeps serving"
            )
        console.print(f"✓ Disk: {gib(free)} free on {escape(str(db_path))}, a rebuild needs {gib(need)}")
        self.build_db_path = db_path

    def check_disk_during_build(self) -> None:
        """
        Between two batches of a rebuild over a live index: stop it before the disk fills.

        Raises:
            CheckFailedError: Free space fell under BUILD_DISK_FLOOR
        """
        self.check_disk_floor(self.build_db_path, "during the build",
                              "The build was stopped and its index deleted")

    def check_disk_floor(self, db_path: Optional[Path], during: str, stopped: str) -> None:
        """
        Stop a rebuild, or the update that replaces a failed one, before the disk that
        holds Meilisearch's database (db_path; None: not on this host) fills up.

        Raises:
            CheckFailedError: Free space is under BUILD_DISK_FLOOR
        """
        if db_path is None:
            return
        free = free_disk_bytes(db_path)
        if free < BUILD_DISK_FLOOR:
            raise CheckFailedError(
                f"the disk is filling up {during}: {gib(free)} free on {db_path} "
                f"(under {gib(BUILD_DISK_FLOOR)}). {stopped}; the live index keeps serving"
            )

    def wait_until_available(self) -> bool:
        """
        Wait (up to MEILISEARCH_RECOVERY_SECONDS) until Meilisearch answers its health
        check: after a request failed mid-rebuild, it may be restarting.

        Returns:
            Whether it answered
        """
        deadline = time.monotonic() + MEILISEARCH_RECOVERY_SECONDS
        waited = False
        while True:
            try:
                if self.client.health().get('status') == 'available':
                    if waited:
                        console.print("[green]✓ Meilisearch is answering again[/green]")
                    return True
            except MeilisearchError:
                pass
            if time.monotonic() >= deadline:
                console.print(f"[red]Meilisearch didn't answer within {MEILISEARCH_RECOVERY_SECONDS} s[/red]")
                return False
            if not waited:
                console.print("[yellow]Waiting for Meilisearch to answer again...[/yellow]")
                waited = True
            time.sleep(2)

    def apply_settings_if_changed(self, index: Index, current: Dict[str, Any], in_place: bool = False) -> None:
        """
        Update the live index's settings (current) only where they differ from INDEX_SETTINGS.

        Args:
            in_place: The update after a failed rebuild, which is due because the live index
                lacks a new attribute or rule: the settings that re-index every document
                (REINDEXING_SETTINGS) would do so while the index serves and /health says
                indexing, so none is changed but the filterable attributes gaining
                index_gen, which the update's deletes need. The next rebuild brings them.
        """
        changes = settings_to_update(current, INDEX_SETTINGS)
        if in_place:
            changes = {name: value for name, value in changes.items() if name not in REINDEXING_SETTINGS}
            if f"{INDEX_GEN_ATTRIBUTE} (filterableAttributes)" in missing_index_attributes(current):
                changes['filterableAttributes'] = list(current.get('filterableAttributes') or []) + [INDEX_GEN_ATTRIBUTE]
        if not changes:
            console.print("✅ Index settings unchanged")
            return
        console.print(f"🔧 Updating index settings: {', '.join(sorted(changes))}")
        self.wait_for_task(index.update_settings(changes), "update index settings")
        console.print("✅ Index settings configured")
    
    def process_file(self, file_path: Path) -> List[Dict]:
        """Process a single markdown file into documents"""
        try:
            # Process with document processor (it reads the file internally)
            documents = self.document_processor.process_document(str(file_path))
            return documents
                
        except Exception as e:
            console.print(f"[red]Error processing {escape(printable_path(file_path))}: {escape(str(e))}[/red]")
            self.stats['errors'] += 1
            return []
    
    def add_documents_batch(self, index: Index, documents: List[Dict[str, Any]]) -> None:
        """
        Send one batch and wait for it, in full and incremental mode alike: its files'
        hashes are saved only once every batch has been indexed.

        Raises:
            TaskFailedError: Meilisearch didn't index the batch
        """
        self.wait_for_task(index.add_documents(documents), f"add {len(documents)} documents")
    
    def run(self, limit: Optional[int] = None, dry_run: bool = False, force: bool = False) -> int:
        """
        Run the indexing process
        
        Args:
            limit: Maximum number of files to process (for testing)
            dry_run: If True, don't actually index documents
            force: If True, rebuild the whole index (by swap) whatever the hashes say

        Returns:
            The exit code. 0 when every Meilisearch task succeeded: files that can't be
            indexed are logged, counted and left out, so one bad file can't fail every
            future run. 1 when a task failed, Meilisearch couldn't be reached, a safety
            check failed (an incomplete image, too few documents in a new index) or the
            hash file couldn't be saved: the run stops there and saves no hashes, so the
            next run indexes the same files again (an update records the files it sends
            as pending first, so one removed since has its documents deleted), and the
            live index keeps serving.
            Also 1 when a due rebuild failed before its swap: the live index is then
            updated in place instead (new, changed and removed files), and the next run
            retries the rebuild.
        """
        try:
            self._run(limit=limit, dry_run=dry_run, force=force)
        except RebuildFailedError as e:
            self.print_summary()
            console.print(f"\n[red]✗ Rebuild failed: {escape(str(e))}[/red]")
            console.print("[red]  The live index was updated in place instead; the next run retries the rebuild[/red]")
            return 1
        except (TaskFailedError, CheckFailedError, BuildFailedError, MeilisearchError, OSError) as e:
            # The cause comes last, after the summary, where a reader looks first
            self.print_summary()
            console.print(f"\n[red]✗ Indexing aborted: {escape(str(e))}[/red]")
            console.print("[red]  No hashes saved: the next run indexes these files again[/red]")
            return 1
        return 0

    def _run(self, limit: Optional[int], dry_run: bool, force: bool) -> None:
        """The indexing run (see run). Raises on a failed task or check."""
        if force:
            console.print("\n[bold]Apple Documentation Meilisearch Indexer - Full Rebuild Mode[/bold]\n")
            console.print(f"[yellow]⚠️  This rebuilds the entire index in '{escape(self.build_index_name)}' "
                          f"and swaps it in; the live index keeps serving until then[/yellow]")
        else:
            console.print("\n[bold]Apple Documentation Meilisearch Indexer[/bold]\n")
            console.print("🔍 Checking for documentation updates...")
        
        # Discover files
        console.print("🔍 Discovering markdown files...")
        all_files = self.discover_markdown_files()
        file_count = len(all_files)
        self.stats['total_files'] = file_count
        
        # Count files by framework
        framework_counts: Dict[str, int] = defaultdict(int)
        for file_path in all_files:
            parts = file_path.relative_to(self.docs_path).parts
            if parts:
                framework = parts[0]
                framework_counts[framework] += 1
        
        console.print(f"📁 Found {file_count} markdown files across {len(framework_counts)} frameworks")
        console.print(f"   Top frameworks: {', '.join(f'{escape(k)}:{v}' for k, v in sorted(framework_counts.items(), key=lambda x: x[1], reverse=True)[:5])}")
        
        files = all_files
        if limit:
            files = all_files[:limit]
            console.print(f"[yellow]Limited to {limit} files[/yellow]")

        stored_hashes, state = self.load_hashes()
        console.print(f"\n📋 Existing hashes: {len(stored_hashes)} files")

        if dry_run:
            # No Meilisearch: process and validate what an update would send
            hashes = self.hash_files(files, all_files)
            to_index = self.changed_files(files, hashes, {} if force else stored_hashes)
            self.stats['skipped'] = len(hashes) - len(to_index)
            self.index_files(None, to_index, hashes)
            console.print(f"\n[yellow]Dry run: Would index {self.stats['chunks_created']} documents[/yellow]")
        else:
            self.index_or_rebuild(all_files, files, stored_hashes, state, force)

        self.print_summary()
        left_out = self.stats['errors'] + self.stats['invalid']
        if left_out:
            console.print(f"[yellow]⚠️  {left_out} file(s) left out of the index (errors above); "
                          f"they are retried on the next run[/yellow]")

    def changed_files(self, files: List[Path], hashes: Dict[str, str],
                      stored_hashes: Dict[str, str]) -> List[Path]:
        """The read files whose content isn't the stored one (new or changed)"""
        changed = []
        for file_path in files:
            key = self.relative_key(file_path)
            if key in hashes and stored_hashes.get(key) != hashes[key]:
                changed.append(file_path)
        return changed

    def index_or_rebuild(self, all_files: List[Path], files: List[Path], stored_hashes: Dict[str, str],
                         state: Dict[str, Any], force: bool) -> None:
        """
        Update the live index, or rebuild it when a rebuild is due (or forced). A due
        rebuild that fails before its swap, or is not started for lack of disk for a
        second index, is followed by the update, so a rebuild that keeps failing never
        stops new docs and Apple's removals from reaching search.

        Raises:
            RebuildFailedError: The rebuild failed and the update was applied instead
        """
        file_count = len(all_files)
        live = self.get_index(self.index_name)
        live_docs = self.document_count(self.index_name) if live else 0
        if live:
            console.print(f"📚 Live index '{escape(self.index_name)}': {live_docs:,} documents, "
                          f"created {escape(str(live.get('createdAt')))}")

        # Nothing is written before the image is known to be complete
        self.check_image(file_count, live_docs)

        live_settings: Dict[str, Any] = self.client.index(self.index_name).get_settings() if live else {}
        reason = "--force" if force else self.rebuild_reason(live, state, live_settings)
        hashes = self.hash_files(files, all_files)
        to_index = self.changed_files(files, hashes, stored_hashes)
        present = {self.relative_key(f) for f in all_files}
        removed = sorted(key for key in stored_hashes if key not in present)
        if reason is None:
            # Before the 25% rule: the files it sends again count as changed. Not with --limit:
            # the graph holds only some of the files, so every other page would look changed
            if len(files) == file_count:
                to_index = to_index + self.drifted_files(state, live_settings, hashes, to_index)
            changed = len(to_index) + len(removed)
            if changed > REBUILD_CHANGED_FRACTION * file_count:
                reason = (f"{changed:,} of {file_count:,} files changed "
                          f"(more than {REBUILD_CHANGED_FRACTION:.0%})")

        # Every document of an index this indexer built carries index_gen (the hash file
        # records a processor version); one without it was added by an older indexer since
        older_documents = state.get("processor_version") is not None

        if live is not None and reason is None:
            console.print(f"Mode: Incremental update ({len(to_index):,} new or changed files, "
                          f"{len(removed):,} removed)")
            self.update(all_files, to_index, removed, hashes, stored_hashes, str(live.get('createdAt')),
                        live_settings, reindex_older=older_documents)
            return

        console.print(f"Mode: Rebuild by swap ({escape(str(reason))})")
        if live is not None and len(files) < file_count:
            raise CheckFailedError(
                f"--limit would swap in an index of {len(files):,} of the {file_count:,} files in place "
                f"of the whole live index: a rebuild with --limit is only done on a fresh index. "
                f"Nothing was swapped, added or deleted"
            )
        stats_before = dict(self.stats)
        try:
            self.rebuild(files, hashes, live is not None, live_docs)
        except BuildFailedError as e:
            if live is None or force:
                raise
            # The live index and its hash file are as they were, and an update never
            # deletes a current file's documents (the image is complete): apply it, and
            # record the rebuild as still due (the update saves that before it changes
            # anything), so every start retries it until it succeeds
            console.print(f"[red]✗ Rebuild failed before its swap: {escape(str(e))}[/red]")
            # A crashed or OOM-killed Meilisearch is back within seconds (supervisord): wait
            # for it, or the update would fail too and no change would reach search
            self.wait_until_available()
            console.print(f"Mode: Incremental update instead ({len(to_index):,} new or changed files, "
                          f"{len(removed):,} removed); the live index keeps serving")
            self.stats.update(stats_before)  # count the update, not the abandoned build
            still_due = {"processor_version": state.get("processor_version"),
                         "rebuild_due": str(state.get("rebuild_due") or reason)}
            # It can re-index more than REBUILD_CHANGED_FRACTION of the files in place, after
            # a rebuild skipped or stopped for lack of disk: it stops at the build's floor too
            self.update(all_files, to_index, removed, hashes, stored_hashes, str(live.get('createdAt')),
                        live_settings, still_due, reindex_older=older_documents,
                        disk_floor_path=meilisearch_db_path())
            raise RebuildFailedError(str(e)) from e

    def hash_files(self, files: List[Path], all_files: Optional[List[Path]] = None) -> Dict[str, str]:
        """
        Content hash of each file, by hash-file key. A file that can't be read is logged,
        counted and left out. The same read gives what a document takes from the other pages:
        the links between them, which set self.importance and self.linked_by (LinkGraph),
        the platforms of the module pages (self.module_platforms, self.inheriting), and
        where each type page's inherited members are (self.ancestors). Every run
        that sends documents needs them, and one that sends none has already read the files
        for their hashes.

        Args:
            all_files: Every page the links may lead to (files, when it is not given; a run
                with --limit reads only some, and a page whose module page it doesn't read
                has no platform)
        """
        hashes: Dict[str, str] = {}
        extractor = self.metadata_extractor
        graph = LinkGraph((self.relative_key(f) for f in (files if all_files is None else all_files)),
                          lambda key, text: extractor.extract_framework(text, str(self.docs_path / key)))
        module_platforms: Dict[str, Set[str]] = defaultdict(set)
        self.inheriting = {}
        self.ancestors = {}
        relations: Dict[str, Tuple[List[str], List[str]]] = {}
        types: Set[str] = set()
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("{task.completed}/{task.total}"),
            console=console
        ) as progress:
            task = progress.add_task("Checking files...", total=len(files))
            for file_path in files:
                try:
                    key = self.relative_key(file_path)
                    hashes[key], text = self.read_page(file_path)
                    graph.add(key, text)
                    if f'\n## {RELATIONSHIPS_HEADING}' in text:
                        relations[key] = relationship_links(text)
                        for group in relations[key]:
                            group[:] = [page for dest in group if (page := graph.resolve(dest, key)) and page != key]
                        if extractor.extract_kind(text) in TYPE_KINDS:
                            types.add(key)
                    listed = extractor.extract_availability_platforms(text)
                    if listed is None:
                        self.inheriting[key] = extractor.extract_framework(text, str(file_path)).lower()
                    elif is_module_page(key) or extractor.extract_kind(text) == 'module':
                        module_platforms[extractor.extract_framework(text, str(file_path)).lower()] |= listed
                except OSError as e:
                    console.print(f"[red]Error reading {escape(printable_path(file_path))}: {escape(str(e))}[/red]")
                    self.stats['errors'] += 1
                progress.update(task, advance=1)
        self.ancestors = {key: tiers for key in types if (tiers := ancestor_tiers(key, relations))}
        self.importance = graph.importance()
        self.linked_by = graph.linked_by()
        self.module_platforms = {framework: sorted(platforms) for framework, platforms in module_platforms.items()}
        return hashes

    def stamp_documents(self, key: str, documents: List[Dict[str, Any]]) -> None:
        """Set on every document of a page (key) what this run gives it besides its file's
        content: index_gen, its importance, the frameworks whose pages link to it (none: no
        field), a type's ancestor tiers (none: no field), and, for a page without an
        Availability list, its framework's module page's platforms (none: no platform)"""
        linked_by = self.linked_by.get(key)
        tiers = self.ancestors.get(key)
        for document in documents:
            if key in self.inheriting:
                document['platforms'] = self.module_platforms.get(self.inheriting[key], [])
            document[INDEX_GEN_ATTRIBUTE] = self.index_gen
            document[IMPORTANCE_ATTRIBUTE] = self.importance.get(key, 0)
            if linked_by:
                document[LINKED_BY_ATTRIBUTE] = list(linked_by)
            if tiers:
                document[ANCESTORS_ATTRIBUTE] = [list(tier) for tier in tiers]

    def index_files(self, index: Optional[Index], files: List[Path],
                    hashes: Dict[str, str], after_batch: Optional[Callable[[], None]] = None) -> Dict[str, str]:
        """
        Process the files and send their documents in batches (none when index is None,
        a dry run), stamped with this run's index_gen.

        Args:
            after_batch: Called after each batch has been indexed (it may raise to stop)

        Returns:
            The hashes of the files whose documents were all sent
        """
        new_hashes: Dict[str, str] = {}
        pending_batch: List[Dict[str, Any]] = []

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            TextColumn("{task.completed}/{task.total}"),
            TimeRemainingColumn(),
            console=console
        ) as progress:

            task = progress.add_task("Processing files...", total=len(files))

            for file_path in files:
                relative_path = file_path.relative_to(self.docs_path)

                documents = self.process_file(file_path)
                # A document Meilisearch would reject fails its whole batch: leave the
                # file out (no hash recorded, so it's tried again on the next run)
                problem = find_invalid_document(documents) if documents else None
                if problem:
                    console.print(f"[red]Skipping {escape(printable_path(relative_path))}: {escape(problem)}[/red]")
                    self.stats['invalid'] += 1
                elif documents:
                    self.stamp_documents(str(relative_path), documents)
                    pending_batch.extend(documents)
                    new_hashes[str(relative_path)] = hashes[str(relative_path)]
                    self.stats['processed'] += 1
                    self.stats['chunks_created'] += len(documents)

                    # Send batch to Meilisearch when it's full (memory-efficient)
                    if len(pending_batch) >= self.batch_size:
                        if index is not None:
                            self.add_documents_batch(index, pending_batch)
                            if after_batch is not None:
                                after_batch()
                        pending_batch = []

                    # Log progress for debugging
                    if self.stats['processed'] % 1000 == 0:
                        console.print(f"[dim]Processed {self.stats['processed']} files, created {self.stats['chunks_created']} documents[/dim]")

                progress.update(task, advance=1)

        # Index remaining documents
        if pending_batch and index is not None:
            self.add_documents_batch(index, pending_batch)
            if after_batch is not None:
                after_batch()
        return new_hashes

    def delete_old_documents(self, index: Index, file_paths: List[str]) -> None:
        """
        Delete the documents of these file_path values that this run didn't send:
        documents of removed files, and documents a re-indexed file no longer has (fewer
        chunks, a chunked file that became one document or the reverse). Only called once
        every add of the run has succeeded, so a file is never missing from search.
        """
        for start in range(0, len(file_paths), MAX_FILTER_VALUES):
            chunk = file_paths[start:start + MAX_FILTER_VALUES]
            task = self.wait_for_task(
                index.delete_documents(filter=(
                    f"file_path IN [{', '.join(quote_filter_value(value) for value in chunk)}] "
                    f"AND {INDEX_GEN_ATTRIBUTE} != {quote_filter_value(self.index_gen)}"
                )),
                f"delete old documents of {len(chunk)} files"
            )
            self.stats['documents_deleted'] += int((task.details or {}).get('deletedDocuments') or 0)

    def rebuild(self, files: List[Path], hashes: Dict[str, str], live_exists: bool, live_docs: int) -> None:
        """
        Build the whole index into the build index and swap it in (rename it on a fresh
        volume). The live index serves every search until the swap, and is untouched by
        any failure before it. Over a live index, the build starts only when the disk has
        room for it, and stops when the disk fills up (check_disk_for_build).

        Raises:
            BuildFailedError: A task, check or request failed before the swap
        """
        build = self.build_index_name
        file_count = len(files)  # the files this run indexes (fewer with --limit)
        swapped = False
        try:
            if self.index_exists(build):
                console.print(f"[yellow]Deleting '{escape(build)}' left by an unfinished rebuild[/yellow]")
                self.wait_for_task(self.client.delete_index(build), f"delete index '{build}'")
            if live_exists:
                # After the leftover's deletion. Meilisearch reports it succeeded, then removes
                # its files on a thread of its own (v1.49 and v1.60), so this check may still
                # count them: that can only refuse a rebuild (retried at the next start), never
                # let one fill the disk
                self.check_disk_for_build()
            self.wait_for_task(self.client.create_index(build, {'primaryKey': 'id'}), f"create index '{build}'")
            console.print(f"[green]Created index '{escape(build)}'[/green]" + (
                " (the live index keeps serving until the swap)" if live_exists else
                f" (renamed to '{escape(self.index_name)}' when complete)"))
            build_index = self.client.index(build)
            console.print("🔧 Configuring index settings...")
            self.wait_for_task(build_index.update_settings(INDEX_SETTINGS), "configure index settings")
            console.print("✅ Index settings configured")

            console.print(f"\n🔄 Full rebuild - processing all {len(hashes)} files")
            new_hashes = self.index_files(build_index, [f for f in files if self.relative_key(f) in hashes], hashes,
                                          after_batch=self.check_disk_during_build)
            console.print(f"\n[green]✓ Indexed {self.stats['chunks_created']} documents[/green]")

            built = self.document_count(build)
            if built < MIN_INDEXED_FRACTION * file_count:
                raise CheckFailedError(
                    f"the new index has {built:,} documents for {file_count:,} files (under "
                    f"{MIN_INDEXED_FRACTION:.0%}): not swapped in, the live index keeps serving"
                )
            if expected_file_count() is None and built < MIN_INDEXED_FRACTION * live_docs:
                raise CheckFailedError(
                    f"the new index has {built:,} documents, the live index {live_docs:,} (under "
                    f"{MIN_INDEXED_FRACTION:.0%}), and no DOC_FILE_COUNT to tell a removal from a "
                    f"truncated image: not swapped in, the live index keeps serving"
                )

            if live_exists:
                self.wait_for_task(self.client.swap_indexes([{"indexes": [self.index_name, build]}]),
                                   f"swap '{build}' with '{self.index_name}'")
                swapped = True
                console.print(f"[green]✓ Swapped the new index in as '{escape(self.index_name)}' "
                              f"({built:,} documents)[/green]")
                # The old index now has the build's name
                self.wait_for_task(self.client.delete_index(build), f"delete the old index (now '{build}')")
            else:
                # A swap needs both indexes; rename needs the target to be missing
                self.wait_for_task(
                    self.client.swap_indexes([{"indexes": [build, self.index_name], "rename": True}]),
                    f"rename '{build}' to '{self.index_name}'"
                )
                swapped = True
                console.print(f"[green]✓ Renamed the new index to '{escape(self.index_name)}' "
                              f"({built:,} documents)[/green]")
        except (TaskFailedError, CheckFailedError, MeilisearchError) as e:
            self.discard_build_index()
            if swapped:
                raise
            raise BuildFailedError(str(e)) from e
        except Exception:
            self.discard_build_index()
            raise
        finally:
            self.build_db_path = None

        live = self.get_index(self.index_name)
        if live is None:
            raise CheckFailedError(f"'{self.index_name}' is missing after the swap")

        # Every task so far succeeded: record the run, then save the hashes last (bound to
        # the new index), so a failure before this point rebuilds again on the next run
        self.update_metadata(content_changed=True, force_rebuild=True)
        self.save_hashes(new_hashes, str(live.get('createdAt')))

    def files_by_filter_key(self, all_files: List[Path], keys: Set[str]) -> Dict[str, List[Path]]:
        """The current files whose file_path a filter compares as one of keys (filter_key)"""
        files_by_key: Dict[str, List[Path]] = defaultdict(list)
        if keys:
            for file_path in all_files:
                key = filter_key(self.file_path_value(self.relative_key(file_path)))
                if key in keys:
                    files_by_key[key].append(file_path)
        return files_by_key

    def older_document_paths(self, index: Index) -> List[str]:
        """
        The file_path of every document in the index without index_gen: documents an
        older indexer (a rollback) added. index_gen must be filterable.
        """
        paths: Set[str] = set()
        offset = 0
        while True:
            results = index.get_documents({
                "filter": f"{INDEX_GEN_ATTRIBUTE} NOT EXISTS",
                "fields": ["file_path"],
                "limit": DOCUMENT_FETCH_LIMIT,
                "offset": offset,
            })
            documents = [dict(document) for document in results.results]
            paths.update(str(document["file_path"]) for document in documents if document.get("file_path"))
            offset += len(documents)
            if not documents or offset >= int(results.total):
                return sorted(paths)

    def drifted_files(self, state: Dict[str, Any], live_settings: Dict[str, Any],
                      hashes: Dict[str, str], to_index: List[Path]) -> List[Path]:
        """
        The files, other than to_index, whose live documents differ from what an update
        would send for them in the fields they take from the other pages: imp, linked_by,
        the platforms of a page without an Availability list (its module page's) and
        ancestors. A change to a linking page, a module page or a superclass can change
        these values while the file itself stays the same. The update's add-then-sweep
        replaces its documents too. A run with no such file queues no task: it only reads.

        A field is compared only when the live documents hold it: they were built by this
        processor version (the hash file records it) and, for an indexed field, the live
        settings list it.
        Never raises: a read that fails is logged, and the update goes on without these files
        (the next start compares again).
        """
        fields = [field for field in (IMPORTANCE_ATTRIBUTE, LINKED_BY_ATTRIBUTE, 'platforms')
                  if lists_attribute(live_settings, field)]
        fields.append(ANCESTORS_ATTRIBUTE)
        if state.get("processor_version") != PROCESSOR_VERSION:
            return []
        have = {self.relative_key(f) for f in to_index}
        # Each key's file_path, built by prefix: file_path_value's Path parsing of 400K keys was
        # half this comparison's time (the same value: a key is a normalized relative path)
        prefix = self.file_path_value("_")[:-1]
        by_value = {prefix + key: key for key in hashes if key not in have}
        drifted: Dict[str, Set[str]] = {}
        try:
            index = self.client.index(self.index_name)
            offset, total, moved = 0, None, False
            while True:
                results = index.get_documents({"fields": ["file_path"] + fields, "limit": DOCUMENT_FETCH_LIMIT,
                                               "offset": offset})
                documents = [dict(document) for document in results.results]
                moved = moved or (total is not None and int(results.total) != total)
                total = int(results.total)
                offset += len(documents)
                for document in documents:
                    key = by_value.get(str(document.get("file_path")))
                    if key is None:
                        continue
                    if (IMPORTANCE_ATTRIBUTE in fields
                            and int(document.get(IMPORTANCE_ATTRIBUTE) or 0) != self.importance.get(key, 0)):
                        drifted.setdefault(key, set()).add(IMPORTANCE_ATTRIBUTE)
                    if (LINKED_BY_ATTRIBUTE in fields
                            and sorted(document.get(LINKED_BY_ATTRIBUTE) or []) != self.linked_by.get(key, [])):
                        drifted.setdefault(key, set()).add(LINKED_BY_ATTRIBUTE)
                    if ('platforms' in fields and key in self.inheriting
                            and sorted(document.get("platforms") or [])
                            != self.module_platforms.get(self.inheriting[key], [])):
                        drifted.setdefault(key, set()).add("platforms")
                    if (ANCESTORS_ATTRIBUTE in fields
                            and (document.get(ANCESTORS_ATTRIBUTE) or []) != self.ancestors.get(key, [])):
                        drifted.setdefault(key, set()).add(ANCESTORS_ATTRIBUTE)
                if not documents or offset >= total:
                    break
        except (MeilisearchError, ValueError, TypeError) as e:
            console.print(f"[yellow]Could not compare the live documents' {', '.join(fields)} with the docs "
                          f"({escape(str(e))}); updating without it[/yellow]")
            return []
        if moved:
            console.print("[yellow]The live index changed while its documents were read: a file may be "
                          "missed here; the next start compares again[/yellow]")
        if drifted:
            counts = {field: sum(field in changed for changed in drifted.values()) for field in fields}
            console.print(f"Also re-indexing {len(drifted)} unchanged file(s) whose documents differ from the "
                          f"docs ({', '.join(f'{field}: {count}' for field, count in counts.items())})")
        return [self.docs_path / key for key in sorted(drifted)]

    def update(self, all_files: List[Path], to_index: List[Path], removed: List[str],
               hashes: Dict[str, str], stored_hashes: Dict[str, str], created_at: str,
               live_settings: Dict[str, Any], still_due: Optional[Dict[str, Any]] = None,
               reindex_older: bool = False, disk_floor_path: Optional[Path] = None) -> None:
        """
        Update the live index in place: add the new and changed files' documents, then
        delete the documents they no longer have and those of removed files.

        Args:
            live_settings: The live index's current settings
            still_due: Saved with the hashes after a failed rebuild (see save_hashes)
            reindex_older: The index was built by this indexer (the hash file records a
                processor version), so a document without index_gen was added by an older
                indexer since (a rollback): its file is indexed again and those documents
                are deleted
            disk_floor_path: Meilisearch's database directory, after a failed rebuild: the
                update stops before its first batch, or between two, when the free space
                on its disk is under BUILD_DISK_FLOOR (a CheckFailedError; no hash is saved
                for the files not indexed, and the live index keeps serving)
        """
        def check_disk() -> None:
            self.check_disk_floor(disk_floor_path, "during the update",
                                  "The update was stopped before its next batch")

        # Before anything changes the live index
        check_disk()
        index = self.client.index(self.index_name)

        # Filters compare file_path normalized (case, Unicode forms), so a delete for one
        # path also deletes the documents of a file whose path compares the same. Every
        # current file with a path touched here is indexed again, so the deletes, which
        # keep this run's documents, spare it.
        touched = ({filter_key(self.file_path_value(self.relative_key(f))) for f in to_index}
                   | {filter_key(self.file_path_value(key)) for key in removed})
        files_by_key = self.files_by_filter_key(all_files, touched)
        reindex = sorted({f for group in files_by_key.values() for f in group
                          if self.relative_key(f) in hashes} | set(to_index))
        if len(reindex) > len(to_index):
            console.print(f"Also re-indexing {len(reindex) - len(to_index)} unchanged file(s) whose "
                          f"file_path a filter can't tell from a changed or removed one")

        # Saved before anything changes the live index: the files about to be sent as
        # pending (see PENDING_HASH), and after a failed rebuild the rebuild as still due
        # (the settings below make index_gen filterable again, which would hide an older
        # indexer's run if the update then stopped)
        pending = {self.relative_key(f): PENDING_HASH for f in reindex}
        if pending or still_due:
            self.save_hashes({**stored_hashes, **pending}, created_at, still_due, log=False)

        # Before any delete: they filter on index_gen
        self.apply_settings_if_changed(index, live_settings, in_place=still_due is not None)

        # An older indexer (a rollback) adds a changed file's documents without index_gen
        # and deletes nothing, so its old documents stay beside them, and the hash file it
        # saved calls the file indexed. The rebuild a return to this indexer starts clears
        # them; until one succeeds, those files are indexed again here, and the sweep below
        # deletes both their older indexer's documents and the stale ones. A document whose
        # file is gone is deleted with it (the image is complete).
        stray_values: List[str] = []
        if reindex_older:
            older = {filter_key(value): value for value in self.older_document_paths(index)}
            new_keys = set(older) - touched
            if new_keys:
                touched |= new_keys
                files_by_key.update(self.files_by_filter_key(all_files, new_keys))
                # (touched holds the removed files' keys already)
                stray_values = sorted(older[key] for key in new_keys if not files_by_key[key])
                more = sorted({f for key in new_keys for f in files_by_key[key]
                               if self.relative_key(f) in hashes} - set(reindex))
                console.print(f"Also re-indexing {len(more)} file(s), and deleting the documents of "
                              f"{len(stray_values)} file(s) no longer here, that an older indexer added "
                              f"documents for (a rollback)")
                if more:
                    reindex = sorted(set(reindex) | set(more))
                    pending.update({self.relative_key(f): PENDING_HASH for f in more})
                    self.save_hashes({**stored_hashes, **pending}, created_at, still_due, log=False)

        self.stats['skipped'] = len(hashes) - len(reindex)
        new_hashes = self.index_files(index, reindex, hashes, after_batch=check_disk)
        if new_hashes:
            console.print(f"\n[green]✓ Indexed {self.stats['chunks_created']} documents[/green]")
        else:
            console.print("\n[green]No new or changed documents to index[/green]")

        # A path whose files weren't all indexed this run keeps its documents (deleting
        # them would take that file out of search): retried on the next run
        complete = {key for key in touched
                    if all(self.relative_key(f) in new_hashes for f in files_by_key[key])}
        deleted_removed = [key for key in removed if filter_key(self.file_path_value(key)) in complete]
        values = sorted({self.file_path_value(self.relative_key(f)) for key in complete for f in files_by_key[key]}
                        | {self.file_path_value(key) for key in deleted_removed}
                        | set(stray_values))
        if values:
            self.delete_old_documents(index, values)
            console.print(f"🧹 Deleted {self.stats['documents_deleted']} old documents "
                          f"({len(deleted_removed)} removed files)")
        held = len(removed) - len(deleted_removed)
        if held:
            console.print(f"[yellow]Kept the documents of {held} removed file(s) whose file_path compares "
                          f"the same as a file left out this run; retried on the next run[/yellow]")
        self.stats['removed'] = len(deleted_removed)

        # Every task so far succeeded: record the run, then save the hashes last, so
        # a failure before this point leaves the files to be indexed again
        self.update_metadata(content_changed=bool(new_hashes or deleted_removed or stray_values), force_rebuild=False)
        if pending or deleted_removed:
            # Removed files' keys are dropped, so their deletes aren't sent again. A file
            # left out this run had none of its documents sent: it keeps its stored entry
            gone = set(deleted_removed)
            kept = {key: value for key, value in stored_hashes.items() if key not in gone}
            self.save_hashes({**kept, **new_hashes}, created_at, still_due)

    def discard_build_index(self) -> None:
        """
        Best effort, after a failed rebuild: free the build index's disk space now (once
        Meilisearch answers again, if the failure was that it went down)
        """
        try:
            self.wait_until_available()
            if self.index_exists(self.build_index_name):
                self.wait_for_task(self.client.delete_index(self.build_index_name),
                                   f"delete index '{self.build_index_name}'")
                console.print(f"[yellow]Deleted the unfinished '{escape(self.build_index_name)}'[/yellow]")
        except (TaskFailedError, MeilisearchError) as e:
            console.print(f"[yellow]Could not delete '{escape(self.build_index_name)}' "
                          f"(the next rebuild deletes it first): {escape(str(e))}[/yellow]")
    
    def update_metadata(self, content_changed: bool = True, force_rebuild: bool = False) -> None:
        """
        Store metadata about the indexing run in Meilisearch.

        Raises:
            TaskFailedError: The meta index couldn't be created or written
            MeilisearchError: The stored metadata couldn't be read (other than not found)
        """
        meta_index_name = f"{self.index_name}-meta"

        # Create the metadata index on first use
        if not self.index_exists(meta_index_name):
            self.wait_for_task(
                self.client.create_index(meta_index_name, {'primaryKey': 'id'}),
                f"create index '{meta_index_name}'"
            )

        meta_index = self.client.index(meta_index_name)

        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")

        # Get existing metadata to preserve values if appropriate
        existing: Dict[str, Any] = {}
        try:
            doc = meta_index.get_document("index_metadata")
            # get_document returns Document object, not dict - must convert
            existing = dict(doc) if doc else {}
        except MeilisearchApiError as e:
            if e.code != "document_not_found":
                raise

        # Store metadata
        metadata = {
            "id": "index_metadata",
            "last_indexed": now,  # When indexing completed
            "last_updated": now if content_changed else existing.get("last_updated"),
            # last_index_full: Only set by a rebuild (when its index was swapped in)
            "last_index_full": now if force_rebuild else existing.get("last_index_full"),
            "documents_indexed": self.stats['chunks_created'],
            "files_processed": self.stats['processed'],
            "total_files": self.stats['total_files']
        }

        self.wait_for_task(meta_index.add_documents([metadata]), f"write '{meta_index_name}'")
        console.print(f"[green]✓ Updated index metadata[/green]")

    def print_summary(self) -> None:
        """Print indexing summary"""
        duration = time.time() - self.stats['start_time']

        table = Table(title="Indexing Summary", show_header=False)
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Total Files", str(self.stats['total_files']))
        table.add_row("Files Processed", str(self.stats['processed']))
        table.add_row("Files Skipped", str(self.stats['skipped']))
        table.add_row("Files Removed", str(self.stats['removed']))
        table.add_row("Documents Created", str(self.stats['chunks_created']))
        table.add_row("Documents Deleted", str(self.stats['documents_deleted']))
        table.add_row("Errors", str(self.stats['errors']) if self.stats['errors'] == 0 else f"[red]{self.stats['errors']}[/red]")
        table.add_row("Invalid (left out)", str(self.stats['invalid']) if self.stats['invalid'] == 0 else f"[red]{self.stats['invalid']}[/red]")
        table.add_row("Duration", f"{duration:.2f} seconds")
        
        if self.stats['processed'] > 0:
            rate = self.stats['processed'] / duration
            table.add_row("Processing Rate", f"{rate:.1f} files/second")
        
        console.print("\n")
        console.print(table)


def main() -> None:
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Index Apple Developer Documentation to Meilisearch"
    )
    parser.add_argument(
        "--url",
        default=os.getenv("MEILI_HTTP_ADDR", "http://localhost:7700"),
        help="Meilisearch URL (default: http://localhost:7700 or MEILI_HTTP_ADDR env)"
    )
    parser.add_argument(
        "--api-key",
        default=os.getenv("MEILI_MASTER_KEY", ""),
        help="Meilisearch API key (default: MEILI_MASTER_KEY env)"
    )
    parser.add_argument(
        "--docs-path",
        default="../documentation",
        help="Path to documentation directory (default: ../documentation)"
    )
    parser.add_argument(
        "--index",
        default="apple-docs",
        help="Meilisearch index name (default: apple-docs)"
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=10000,
        help="Batch size for indexing (default: 10000)"
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit number of files to process (for testing; a rebuild with it is only done on a fresh index)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Process files but don't index to Meilisearch"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Rebuild the whole index now (built beside the live index and swapped in), ignoring hash cache"
    )
    parser.add_argument(
        "--hash-file",
        help="Path to store file hashes for incremental updates (default: auto-detect)"
    )

    args = parser.parse_args()

    # Determine hash file location
    # In Docker, use /data/logs/ for persistence across container restarts
    # Locally, use ../.hashes/ relative to scripts directory
    if args.hash_file:
        hash_file = args.hash_file
    elif Path("/data/logs").exists():
        # Running in Docker
        hash_file = "/data/logs/meilisearch_hashes.json"
    else:
        # Running locally
        hash_file = str(Path(__file__).parent.parent / ".hashes" / "meilisearch_hashes.json")
    
    # Validate Meilisearch connection
    if not args.dry_run:
        try:
            client = meilisearch.Client(args.url, args.api_key)
            health = client.health()
            console.print(f"[green]✓ Connected to Meilisearch at {escape(args.url)}[/green]")
        except Exception as e:
            console.print(f"[red]✗ Could not connect to Meilisearch at {escape(args.url)}: {escape(str(e))}[/red]")
            console.print("[yellow]Make sure Meilisearch is running and accessible[/yellow]")
            sys.exit(1)
    
    # Run indexer
    indexer = MeilisearchIndexer(
        meilisearch_url=args.url,
        api_key=args.api_key,
        docs_path=args.docs_path,
        index_name=args.index,
        batch_size=args.batch_size,
        hash_file=hash_file
    )

    console.print(f"[dim]Hash file: {escape(hash_file)}[/dim]")
    
    sys.exit(indexer.run(limit=args.limit, dry_run=args.dry_run, force=args.force))


if __name__ == "__main__":
    main()