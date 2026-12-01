import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PART = ROOT / "MARKETING/research/_parts/graph_api.md"
RAW = Path("/tmp/gapi_raw")
URL = "https://developers.facebook.com/docs/instagram-platform/content-publishing"
FORMATS = ["Foto", "Reels", "Karussell", "Stories"]


def formate_section():
    text = PART.read_text(encoding="utf-8")
    start = text.index("## Formate")
    rest = text[start + len("## Formate"):]
    m = re.search(r"\n## ", rest)
    return rest[: m.start()] if m else rest


def format_rows():
    return [
        [c.strip() for c in line.strip().strip("|").split("|")]
        for line in formate_section().splitlines()
        if re.match(r"\|\s*F\d+\s*\|", line)
    ]


def raw_text():
    if not RAW.is_dir():
        return ""
    return "".join(
        p.read_text(encoding="utf-8", errors="replace")
        for p in sorted(RAW.iterdir())
        if p.is_file()
    )


def test_one_row_per_format_in_order():
    rows = format_rows()
    assert len(rows) == 4
    for i, (row, name) in enumerate(zip(rows, FORMATS), start=1):
        assert len(row) == 6, row
        assert row[0] == f"F{i}"
        assert row[1].startswith(name + ":"), row


def test_rows_are_quoted_or_unverified():
    raw = raw_text()
    for row in format_rows():
        status, url, date, quote = row[2], row[3], row[4], row[5]
        if status == "nicht verifiziert":
            assert url == "" and quote == "", row
        else:
            assert url == URL, row
            assert date == "2026-11-30", row
            assert quote and quote in raw, row


def test_handoff_under_section():
    section = formate_section()
    assert "### Übergabe Formate" in section
    assert "Belegt:" in section and "Offen:" in section


def test_section_has_no_dashes_or_list_dashes():
    section = formate_section()
    assert "—" not in section and "–" not in section
    assert not re.search(r"\w-\w", section)
    assert not re.search(r"^\s*[-*] ", section, re.M)


def test_section_has_no_forbidden_terms():
    section = formate_section().lower()
    for term in ["etsy", "shop", "pinterest", "versand", "€", "eur "]:
        assert term not in section, term
