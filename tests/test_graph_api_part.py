import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PART = ROOT / "MARKETING/research/_parts/graph_api.md"


def read():
    return PART.read_text(encoding="utf-8")


def table_rows(text):
    return [line for line in text.splitlines() if re.match(r"\|\s*G\d+\s*\|", line)]


def section_of(text, heading):
    start = text.index(heading) + len(heading)
    rest = text[start:]
    m = re.search(r"\n## ", rest)
    return rest[: m.start()] if m else rest


def test_file_exists_with_table_header():
    text = read()
    assert "| Nr | Aussage | Quelle | Zugriff | Zitat | Status |" in text
    assert "## Vorbemerkung" in text
    for u in ["U1 |", "U1m |", "U2m |"]:
        assert f"| {u}" in text


TOPICS = [
    "Foto",
    "Reels",
    "Karussell",
    "Stories",
    "Kontoart",
    "Veröffentlichungslimit pro 24 Stunden",
    "Berechtigungen",
]


def test_seven_topic_rows_in_order_and_unverified():
    rows = table_rows(read())
    assert len(rows) == len(TOPICS) == 7
    for i, row in enumerate(rows, start=1):
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        assert len(cells) == 6, row
        assert cells[0] == f"G{i}", row
        assert cells[1].startswith(TOPICS[i - 1] + ":"), row
        assert cells[5] == "nicht verifiziert", row
        assert cells[2] == "", row
        assert cells[3] == "", row
        assert cells[4] == "", row


def test_statements_contain_no_numbers_except_topic_label():
    for row in table_rows(read()):
        statement = row.strip().strip("|").split("|")[1]
        statement = statement.replace("24 Stunden", "")
        assert not re.search(r"\d", statement), row


def test_intro_note_present():
    text = read()
    section = section_of(text, "## Vorbemerkung")
    assert "nicht im Browser Wort für Wort geprüft" in section
    assert "kein Browser verfügbar" in section
    assert "G1 Foto, G2 Reels und G3 Karussell" in section
    assert "U1" in section
    assert "30.11.2026" not in text


def test_open_point_has_no_decision():
    section = section_of(read(), "## Offener Punkt")
    assert "keine Entscheidung" in section
    assert "100" in section and "50" in section
    assert "24 Stunden" in section


def test_no_forbidden_references():
    text = read()
    for term in [
        "/tmp/gapi_raw",
        "curl",
        "gapi-m1-fetch",
        "graph-api-s1-quotes",
        "gapi-m1-quotes",
        "gapi-r-formats-quotes",
    ]:
        assert term not in text, term


def test_no_dashes_as_punctuation():
    text = read()
    assert "—" not in text
    assert "–" not in text
    assert " - " not in text
    assert not re.search(r"\w-\w", re.sub(r"https?://\S+", "", text))


def test_no_prices():
    text = read()
    assert "€" not in text
    assert "EUR" not in text
