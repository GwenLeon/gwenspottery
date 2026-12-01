import re
from pathlib import Path

PART = Path(__file__).resolve().parent.parent / "MARKETING/research/_parts/business_suite.md"


def _prose():
    text = PART.read_text(encoding="utf-8")
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r'"[^"\n]*"', "", text)
    return text


def test_no_dashes_as_punctuation():
    text = _prose()
    assert "—" not in text and "–" not in text
    assert not re.search(r"\s[-‐-―]\s", text.replace("|---|", ""))
    # hyphen between letters in prose (outside URLs and quotes)
    assert not re.search(r"[A-Za-zÄÖÜäöüß]-[A-Za-zÄÖÜäöüß]", text)


def test_unreadable_page_is_recorded_with_handoff():
    text = PART.read_text(encoding="utf-8")
    assert "Seite nicht lesbar" in text
    assert "**Handoff:**" in text


def test_unverified_rows_have_no_source():
    text = PART.read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if re.match(r"\| B\d \|", line)]
    assert len(rows) == 8
    for row in rows:
        if "| nicht verifiziert |" in row:
            assert row.endswith("| | | |"), row
