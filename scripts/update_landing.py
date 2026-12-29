#!/usr/bin/env python3
"""
Bring the numbers on the website up to date with documentation/.

Counts the pages of each framework and set as the indexer does (its framework value), then
rewrites, in the folder --landing names:

- coverage/index.html: every row (new sets join, sets that are gone leave), the totals and the date
- index.html: the totals, and the pages of each set an element names in data-pages="<set>"
- sitemap.xml: the date of those two pages

A set keeps the name and address its row has. A new one takes them from its module page.

Nothing is written when the counts look wrong (a partial checkout), or when a page no longer
has a place this script fills in.

    python scripts/update_landing.py --landing site/release [--docs documentation] [--date YYYY-MM-DD]
"""

import argparse
import html
import logging
import re
import sys
from collections import Counter
from collections.abc import Callable
from datetime import date, datetime, timezone
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

from metadata_extractor import MetadataExtractor

logger = logging.getLogger(__name__)

MIN_PAGES = 300_000
MIN_SETS = 300
MIN_SHARE = 0.9
HEAD_BYTES = 4096
ROUND_TO = 10_000

ROW_RE = re.compile(r'<div id="([^"]+)"><a href="([^"]+)"([^>]*)>(.*?)</a><span>([\d,]+)</span></div>')
LISTING_RE = re.compile(r'(?:<section id="letter-.*?</section>\s*)+(?<=</section>)', re.S)
COUNT_RE = re.compile(r'(<\w+[^>]*\bdata-pages="([^"]+)"[^>]*>)[\d,]+(?=</)')
TITLE_RE = re.compile(r"^# +(\S.*)$", re.M)
OWN_ADDRESS_RE = re.compile(r'^url: "?([^"\n]+)"?$', re.M)
LINK_RE = re.compile(r"\]\((https://developer\.apple\.com/[^)\s]+)\)\*?\s*$", re.M)


class LandingError(Exception):
    """The site can't be updated: nothing was written."""


class Row(NamedTuple):
    set_id: str
    address: str
    name: str
    pages: int


def count_pages(docs: Path) -> tuple[Counter[str], dict[str, Path]]:
    """The pages of each framework value, and the page that stands for each: the one named as
    the set, nearest its root."""
    extractor = MetadataExtractor()
    counts: Counter[str] = Counter()
    fronts: dict[str, tuple[tuple[bool, int, str], Path]] = {}
    for path in docs.rglob("*.md"):
        with path.open("rb") as file:
            text = file.read(HEAD_BYTES).decode("utf-8", errors="replace")
        set_id = extractor.extract_framework(text, str(path))
        counts[set_id] += 1
        rank = (path.stem.lower() != set_id.rsplit("/", 1)[-1].lower(), len(path.parts), path.name)
        if set_id not in fronts or rank < fronts[set_id][0]:
            fronts[set_id] = rank, path
    return counts, {set_id: path for set_id, (_, path) in fronts.items()}


def new_row(set_id: str, pages: int, front: Path, taken: set[str]) -> Row:
    """The row of a set the site doesn't have yet: the title and address of its front page,
    which names its address at the top or links to it at the end."""
    text = front.read_text(encoding="utf-8", errors="replace")
    title, addresses = TITLE_RE.search(text), OWN_ADDRESS_RE.findall(text)[:1] or LINK_RE.findall(text)
    name = title[1].strip() if title else set_id
    if name in taken:
        name = f"{name} ({set_id})"
    if not addresses:
        raise LandingError(f"{set_id}: no address in {front}")
    return Row(set_id, html.escape(addresses[-1]), html.escape(name), pages)


def fill(pattern: "re.Pattern[str]", replacement: str | Callable[["re.Match[str]"], str], text: str, place: str) -> str:
    """text with every match of pattern replaced, which must have at least one."""
    filled, found = pattern.subn(replacement, text)
    if not found:
        raise LandingError(f"no place for {place}")
    return filled


def with_totals(page: str, sets: int, pages: int) -> str:
    """A page with the number of sets and the rounded number of pages, wherever it names them."""
    page = fill(re.compile(r"\b\d{3,}(?= frameworks\b)"), str(sets), page, "the number of sets")
    page = re.sub(r"(?<=\bSee all )\d{3,}\b", str(sets), page)
    page = re.sub(r"(?<=\bAll )\d{3,}(?= Apple frameworks\b)", str(sets), page)
    return re.sub(r"\b[\d,]+(?=\+ pages\b)", f"{pages // ROUND_TO * ROUND_TO:,}", page)


def coverage_page(page: str, rows: list[Row], today: date) -> str:
    """The coverage page with these rows, its totals and date."""
    link = ROW_RE.search(page)
    if not link:
        raise LandingError("no rows on the coverage page")
    letters: dict[str, list[Row]] = {}
    for row in sorted(rows, key=lambda row: (html.unescape(row.name).casefold(), row.set_id)):
        letters.setdefault(html.unescape(row.name)[0].upper(), []).append(row)
    listing = "\n".join(
        f'<section id="letter-{letter}"><h2>{letter}</h2>\n' + "\n".join(
            f'<div id="{row.set_id}"><a href="{row.address}"{link[3]}>{row.name}</a><span>{row.pages:,}</span></div>'
            for row in found) + "\n</section>" for letter, found in sorted(letters.items()))
    page = fill(LISTING_RE, lambda _: listing, page, "the rows")
    page = fill(re.compile(r'<time datetime="[^"]*">[^<]*</time>'),
                f'<time datetime="{today}">{today:%B} {today.day}, {today.year}</time>', page, "the date")
    page = re.sub(r'(?<="dateModified":")[^"]*', str(today), page)
    names = [found.name for letter in sorted(letters) for found in letters[letter]]
    page = re.sub(r"(?<=\bfrom )[^,<\"]+ to [^,<\"]+(?=, with the number of pages)",
                  lambda _: f"{names[0]} to {names[-1]}", page)
    return with_totals(page, len(rows), sum(row.pages for row in rows))


def home_page(page: str, rows: list[Row]) -> str:
    """The home page with the totals and the pages of the sets it names."""
    pages = {row.set_id.lower(): row.pages for row in rows}

    def count(match: "re.Match[str]") -> str:
        if match[2].lower() not in pages:
            raise LandingError(f"the home page names {match[2]}, which has no pages")
        return f"{match[1]}{pages[match[2].lower()]:,}"

    page = fill(COUNT_RE, count, page, "the pages of a set")
    return with_totals(page, len(rows), sum(pages.values()))


def sitemap(text: str, today: date) -> str:
    """The sitemap with today as the date of the home and coverage pages."""
    return fill(re.compile(r"(<loc>https://www\.xdocs\.dev/(?:coverage/)?</loc>\s*<lastmod>)[^<]*"), rf"\g<1>{today}", text,
                "the dates in the sitemap")


def update(docs: Path, landing: Path, today: date) -> tuple[int, int]:
    """Update the site. Returns the number of sets and pages."""
    coverage, home, links = landing / "coverage" / "index.html", landing / "index.html", landing / "sitemap.xml"
    before = {coverage: "", home: "", links: ""}
    for path in before:
        before[path] = path.read_text(encoding="utf-8")
    known = {match[1]: Row(match[1], match[2], match[4], int(match[5].replace(",", "")))
             for match in ROW_RE.finditer(before[coverage])}
    counts, fronts = count_pages(docs)
    total = counts.total()
    if (total < max(MIN_PAGES, MIN_SHARE * sum(row.pages for row in known.values()))
            or len(counts) < max(MIN_SETS, MIN_SHARE * len(known))):
        raise LandingError(f"only {total:,} pages in {len(counts)} sets: is the checkout complete?")
    taken = {html.unescape(row.name) for set_id, row in known.items() if set_id in counts}
    rows = [known[set_id]._replace(pages=pages) if set_id in known else new_row(set_id, pages, fronts[set_id], taken)
            for set_id, pages in counts.items()]
    after = {coverage: coverage_page(before[coverage], rows, today), home: home_page(before[home], rows),
             links: sitemap(before[links], today)}
    for path, text in after.items():
        if text != before[path]:
            path.write_text(text, encoding="utf-8")
    joined, left = sorted(counts.keys() - known.keys()), sorted(known.keys() - counts.keys())
    logger.info(f"{len(rows)} sets, {total:,} pages" + (f"; new: {', '.join(joined)}" if joined else "")
                + (f"; gone: {', '.join(left)}" if left else ""))
    return len(rows), total


def main() -> int:
    """Run from the command line."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Bring the numbers on the website up to date with the docs")
    parser.add_argument("--docs", type=Path, default=root / "documentation")
    parser.add_argument("--landing", type=Path, required=True)
    parser.add_argument("--date", type=date.fromisoformat, default=datetime.now(timezone.utc).date())
    args = parser.parse_args()
    try:
        update(args.docs, args.landing, args.date)
    except (LandingError, OSError, ValueError) as error:
        logger.error(f"The website was not updated: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
