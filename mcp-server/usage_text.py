import ipaddress
import re
from difflib import SequenceMatcher

TEXT_CHARS = 200

LITTLE_WORDS = frozenset(
    "a an and any are as at be between by can do does for from get has have how i if in into is it its my no not of on "
    "or should so that the their then there this to use used using vs versus was we what when where which who why will "
    "with without you your".split())
FRAMEWORK_WORDS = frozenset("appkit swiftui uikit".split())
PLATFORM_WORDS = frozenset("ios ipados macos tvos visionos watchos".split())
TOPIC_WORDS = LITTLE_WORDS | FRAMEWORK_WORDS | PLATFORM_WORDS | frozenset(
    "add api app apple change class code create detect display doc docs documentation enable example examples framework "
    "func function handle hide implement ipad iphone mac make method new objc open property remove set show struct support "
    "swift tutorial type work".split())

WORD_RE = re.compile(r"[^\W_][\w']*")
PIECE_RE = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+")
PAGE_ENDING_RE = re.compile(r"(?:-[a-z0-9]+)?(?:\.[a-z.]+)?\.md$")
DEVICE_RE = re.compile(
    r"\b(?:iphone|ipad|ipod|mac|macbook|imac|apple ?watch|apple ?tv|vision ?pro|airpods?|homepod)s?\b", re.I)
QUESTION_RE = re.compile(r"(?:how|what|whats|what's|why|when|where|which|who|can|does|do|is|are|should)\b|.*\?$", re.I)

SECRETS = (
    (re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), "[email]"),
    (re.compile(r"\b(?!https?://(?:developer\.apple\.com|docs\.swift\.org)/)[A-Za-z][A-Za-z0-9+.-]*://\S+"), "[link]"),
    (re.compile(r"(https?://[^\s?#]+)[?#]\S*"), r"\1"),
    (re.compile(r"((?:/Users|/home|\\Users)[/\\])[^/\\\s]+", re.I), r"\1[name]"),
    (re.compile(r"\b(?:bearer|basic)\s+[\w.~+/=-]{8,}", re.I), "[removed]"),
    (re.compile(r"\b(?:sk|pk|rk|gh[opsur]|github_pat|glpat|xox[abeprs]|hf|npm|pypi)[-_][\w-]{8,}"), "[removed]"),
    (re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{12,}|\bAIza[\w-]{20,}|\beyJ[\w-]{8,}(?:\.[\w-]+)*"), "[removed]"),
    (re.compile(r"\b((?:api[_-]?key|key|token|secret|password|passwd|pwd)[\"']?\s*[:=]\s*[\"']?)"
                r"(?=[^\s\"']*\d)[^\s\"']{8,}", re.I), r"\1[removed]"),
    (re.compile(r"\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b", re.I), "[removed]"),
    (re.compile(r"\b(?=[a-f]*\d)[0-9a-f]{16,}\b", re.I), "[removed]"),
    (re.compile(r"(?<![\w.])\+?(?:\d[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b|\b\d{9,}\b"), "[number]"),
)
LONG_TOKEN_RE = re.compile(r"[A-Za-z0-9_+/=-]{20,}")
ADDRESS_RE = re.compile(r"(?<![\w.:])[0-9A-Fa-f:.]{6,}(?![\w:])")


def looks_random(token: str) -> bool:
    runs = re.findall(r"[a-z]+|[A-Z]+|\d+", token)
    numbers = sum(run.isdigit() for run in runs)
    return numbers >= 5 or (numbers >= 1 and 2 * len(runs) >= len(token))


def is_address(text: str) -> bool:
    try:
        ipaddress.ip_address(text.strip("."))
    except ValueError:
        return False
    return True


def scrub(text: str) -> str:
    text = " ".join("".join(char if char.isprintable() else " " for char in text).split())
    for pattern, replacement in SECRETS:
        text = pattern.sub(replacement, text)
    text = ADDRESS_RE.sub(lambda match: "[address]" if is_address(match[0]) else match[0], text)
    text = LONG_TOKEN_RE.sub(lambda match: "[removed]" if looks_random(match[0]) else match[0], text)
    return text if len(text) <= TEXT_CHARS else text[:TEXT_CHARS - 1] + "…"


def words(text: str, ignored: frozenset[str] = LITTLE_WORDS) -> list[str]:
    found = dict.fromkeys(word.lower() for word in WORD_RE.findall(text))
    return [word for word in found if 1 < len(word) <= 40 and word not in ignored and not word.isdigit()][:20]


def topic(query: str) -> list[str]:
    kept = words(query, TOPIC_WORDS) or words(query)
    return [word[:-1] if len(word) > 3 and word.endswith("s") and not word.endswith("ss") else word for word in kept]


def named(query: str, names: frozenset[str], given: str) -> set[str]:
    return (set(words(query)) & names) | ({given.lower()} if given and given.lower() != "all" else set())


def same_question(one: str, other: str) -> bool:
    first, second = topic(one), topic(other)
    if not first or not second:
        return False
    if 2 * len(set(first) & set(second)) > min(len(first), len(second)):
        return True
    joined = "".join(first), "".join(second)
    return max(map(len, joined)) <= 40 and SequenceMatcher(None, *joined).ratio() >= 0.8


def pieces(text: str) -> set[str]:
    return {piece.lower() for piece in PIECE_RE.findall(text) if len(piece) > 2} - TOPIC_WORDS


def about_page(query: str, path: str) -> bool:
    return bool(pieces(query) & pieces(PAGE_ENDING_RE.sub("", "/".join(path.split("/")[-2:]))))


def shapes(query: str) -> list[str]:
    found = ["device"] if DEVICE_RE.search(query) else []
    if "(" in query:
        return [*found, "call"]
    if " " not in query:
        return [*found, "pattern" if "*" in query or "?" in query else "member" if "." in query else "name"]
    return [*found, "question" if QUESTION_RE.match(query) else "words"]
