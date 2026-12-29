"""The website's numbers follow the docs, and a partial checkout changes nothing."""

import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import update_landing
from update_landing import LandingError, update

HOME = """<meta name="description" content="With 400,000+ pages from 464 frameworks and sets.">
<p>A free MCP server with 400,000+ pages from 464 frameworks and sets.</p>
<p><span class="count" data-pages="MapKit">1,295</span> pages</p>
<a href="/coverage/">See all 464</a>
"""
COVERAGE = """<title>All 464 Apple frameworks and docs in xdocs</title>
<meta name="description" content="Every set, from Map Kit to OldKit, with the number of pages in each.">
<p>464 frameworks and sets. Updated <time datetime="2026-12-01">December 1, 2026</time>.</p>
<section id="letter-M"><h2>M</h2>
<div id="MapKit"><a href="https://developer.apple.com/documentation/MapKit" tabindex="0">MapKit</a><span>1,295</span></div>
</section>
<section id="letter-O"><h2>O</h2>
<div id="OldKit"><a href="https://developer.apple.com/documentation/OldKit" tabindex="0">OldKit</a><span>9</span></div>
</section>
<section class="x-foot"><p>Each name opens the original.</p></section>
"""
SITEMAP = """<url><loc>https://www.xdocs.dev/</loc><lastmod>2026-12-01</lastmod></url>
<url><loc>https://www.xdocs.dev/coverage/</loc><lastmod>2026-12-01</lastmod></url>
<url><loc>https://www.xdocs.dev/privacy.html</loc><lastmod>2026-12-01</lastmod></url>
"""


@pytest.fixture
def site(tmp_path: Path) -> Path:
    for name, text in {"index.html": HOME, "coverage/index.html": COVERAGE, "sitemap.xml": SITEMAP}.items():
        (tmp_path / "landing" / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / "landing" / name).write_text(text, encoding="utf-8")
    pages = {
        "MapKit/mapkit.md": "# MapKit\n\n*[View on Apple Developer](https://developer.apple.com/documentation/MapKit)*",
        "MapKit/marker.md": "# Marker\n",
        "NewKit/newkit.md": "# A \"New\" & Kit\n\n*[View on Apple Developer](https://developer.apple.com/documentation/NewKit)*",
        "SPI/swift-log/Logging/logging.md": '---\nurl: "https://example.org/logging"\nframework: "swift-log/Logging"\n---\n\n# Logging\n\n'
                                              'See [Swift](https://developer.apple.com/documentation/swift)\n',
    }
    for name, text in pages.items():
        path = tmp_path / "documentation" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return tmp_path


def test_the_numbers_follow_the_docs(site: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("MIN_PAGES", "MIN_SETS", "MIN_SHARE"):
        monkeypatch.setattr(update_landing, name, 0)
    monkeypatch.setattr(update_landing, "ROUND_TO", 1)
    assert update(site / "documentation", site / "landing", date(2026, 12, 18)) == (3, 4)

    coverage = (site / "landing" / "coverage" / "index.html").read_text(encoding="utf-8")
    assert '<div id="MapKit"><a href="https://developer.apple.com/documentation/MapKit" tabindex="0">MapKit</a><span>2</span>' in coverage
    assert ('<div id="NewKit"><a href="https://developer.apple.com/documentation/NewKit" tabindex="0">'
            'A &quot;New&quot; &amp; Kit</a><span>1</span>') in coverage
    assert '<div id="swift-log/Logging"><a href="https://example.org/logging" tabindex="0">Logging</a><span>1</span>' in coverage
    assert "OldKit" not in coverage and 'id="letter-O"' not in coverage
    assert '<section id="letter-A"><h2>A</h2>' in coverage
    assert '<time datetime="2026-12-18">December 18, 2026</time>' in coverage
    assert 'content="Every set, from A &quot;New&quot; &amp; Kit to MapKit, with the number of pages in each."' in coverage
    assert '<section class="x-foot"><p>Each name opens the original.</p></section>' in coverage

    home = (site / "landing" / "index.html").read_text(encoding="utf-8")
    assert '<span class="count" data-pages="MapKit">2</span> pages' in home
    assert "With 4+ pages from 3 frameworks and sets." in home and "See all 3" in home
    dates = (site / "landing" / "sitemap.xml").read_text(encoding="utf-8")
    assert dates.count("2026-12-18") == 2 and dates.count("2026-12-01") == 1


def test_a_partial_checkout_changes_nothing(site: Path) -> None:
    with pytest.raises(LandingError, match="is the checkout complete"):
        update(site / "documentation", site / "landing", date(2026, 12, 18))
    assert (site / "landing" / "index.html").read_text(encoding="utf-8") == HOME
    assert (site / "landing" / "coverage" / "index.html").read_text(encoding="utf-8") == COVERAGE
