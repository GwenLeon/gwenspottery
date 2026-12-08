import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PART = ROOT / "MARKETING/research/_parts/graph_api.md"
FORMATS = [("G1", "Foto"), ("G2", "Reels"), ("G3", "Karussell"), ("G8", "Stories")]


def rows():
    return {
        cells[0]: cells
        for cells in (
            [c.strip() for c in line.strip().strip("|").split("|")]
            for line in PART.read_text(encoding="utf-8").splitlines()
            if re.match(r"\|\s*G\d+\s*\|", line)
        )
    }


def test_every_format_has_a_row():
    r = rows()
    for nr, name in FORMATS:
        assert r[nr][1].startswith(name + ":"), r[nr]


def test_format_rows_are_quoted_or_unverified():
    r = rows()
    for nr, _ in FORMATS:
        source, access, quote, status = r[nr][2:6]
        if status == "nicht verifiziert":
            assert source == access == quote == "", r[nr]
        else:
            assert source.startswith("https://developers.facebook.com/"), r[nr]
            assert access and quote, r[nr]


def test_no_forbidden_terms():
    text = PART.read_text(encoding="utf-8").lower()
    for term in ["etsy", "shop", "pinterest", "versand", "€", "eur "]:
        assert term not in text, term
