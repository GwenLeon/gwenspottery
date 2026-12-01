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
    ("G1", "Foto"),
    ("G2", "Reels"),
    ("G3", "Karussell"),
    ("G4", "Foto Parameter"),
    ("G5", "Kontoart"),
    ("G6", "Veröffentlichungslimit pro 24 Stunden"),
    ("G7", "Berechtigungen"),
    ("G8", "Stories"),
    ("G11", "Statusabfrage des Containers"),
    ("G12", "Rate Limit"),
    ("G13", "Hashtags"),
    ("G14", "Markierungen"),
    ("G15", "Thema offen"),
    ("G16", "media_publish"),
]


def test_topic_rows_in_order():
    rows = table_rows(read())
    assert len(rows) == len(TOPICS) == 14
    for row, (nr, topic) in zip(rows, TOPICS):
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        assert len(cells) == 6, row
        assert cells[0] == nr, row
        assert cells[1].startswith(topic + ":"), row
        assert cells[5] in ("verifiziert", "nicht verifiziert"), row


def test_unchecked_topics_stay_unverified():
    rows = {r.strip().strip("|").split("|")[0].strip(): r for r in table_rows(read())}
    for nr in ["G4", "G7", "G11", "G12", "G13", "G14", "G15", "G16"]:
        cells = [c.strip() for c in rows[nr].strip().strip("|").split("|")]
        assert cells[2:] == ["", "", "", "nicht verifiziert"], rows[nr]


def test_intro_note_present():
    section = section_of(read(), "## Vorbemerkung")
    assert "nicht in einem Browser" in section
    assert "mindestens zwei getrennten Abrufen" in section
    assert "keine Testläufe" in section
    assert "aus dem Wortlaut der Aufgabe abgeleitet" in section


def test_g9_g10_not_in_this_file():
    assert not re.search(r"\|\s*G(9|10)\s*\|", read())


def test_open_point_only_points_to_limits_task():
    section = section_of(read(), "## Offener Punkt")
    assert "keine Entscheidung" in section
    assert "100" in section and "50" in section
    assert "24 Stunden" in section
    assert "`graph-api-v3-limits`" in section


def test_no_forbidden_references():
    text = read()
    for term in ["/tmp/gapi_raw", "curl", "gapi-m1-fetch", "graph-api-s1-quotes"]:
        assert term not in text, term


def prose_lines():
    for line in read().splitlines():
        if re.fullmatch(r"\|[\s|:-]*\|", line):
            continue  # table separator row
        line = re.sub(r"https?://\S+", "", line)
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"„[^“]*“", "", line)  # verbatim English quotes keep their hyphens
        yield line


def test_no_dashes_as_punctuation():
    text = read()
    assert "—" not in text and "–" not in text
    assert not re.search(r"^\s*[-*] ", text, re.M), "no list bullets"
    for line in prose_lines():
        assert not re.search(r"[ \t][-‐‑‒―][ \t]", line), line
        assert not re.search(r"\w-\w", line), line


def test_no_prices():
    text = read()
    assert "€" not in text
    assert "EUR" not in text
