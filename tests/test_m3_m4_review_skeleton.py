import re
from pathlib import Path

# c1 (file is in the git index) is checked by the factory with
# `git ls-files --error-unmatch MARKETING/drafts/M3_M4_REVIEW.md`, not here.

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / "MARKETING" / "drafts" / "M3_M4_REVIEW.md"

# Source: same list as tests/test_m3_anzeige.py (FORBIDDEN_TERMS).
# constraints.yaml is not in the worktree, so this list stands in for it.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "preis",
]

DASHES = re.compile(r"[-–—]")
PRICE = re.compile(r"\d+\s*(?:€|EUR)")
TABLE_HEADER = "Nr | Regel-ID | Datei und Zeile | Befehl | Status"
TABLE_SEPARATOR = "|---|---|---|---|---|"


def text():
    return REVIEW.read_text(encoding="utf-8")


def lines():
    return text().splitlines()


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def test_title_and_purpose_are_present():
    assert lines()[0] == "# M3 und M4 Review"
    assert "constraints.yaml Version 2" in text()


def test_verification_table_has_header_and_separator_only():
    table = [l for l in section("Verifikation").splitlines() if l.strip()]
    assert table == [TABLE_HEADER, TABLE_SEPARATOR]


def test_result_is_open_placeholder():
    assert section("Ergebnis").strip() == "offen"


def test_sections_come_in_order():
    body = text()
    assert body.index("## Verifikation") < body.index("## Ergebnis")


def prose_lines():
    # Fenced code blocks hold the exact pytest command, whose "-m" flag is not punctuation.
    prose, fenced = [], False
    for line in lines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            prose.append(line)
    # Table lines carry the required header and separator syntax, so they are skipped.
    return [l for l in prose if not l.startswith("|") and not l.startswith("Nr |")]


def test_no_dashes_as_punctuation_in_prose():
    for line in prose_lines():
        assert not DASHES.search(line), line


def test_no_forbidden_terms():
    body = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in body, term


def without_pytest_output():
    # The pasted pytest output may quote a price from a failing assertion, so only that
    # fenced block is exempt. The rest of the file, including the Testlauf prose, is scanned.
    body = text()
    start = body.index("Ausgabe des Laufs")
    fence_open = body.index("```\n", start) + 4
    fence_close = body.index("\n```", fence_open)
    return body[:fence_open] + body[fence_close:]


def test_no_prices():
    assert not PRICE.search(without_pytest_output())
