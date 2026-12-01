import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "MARKETING/research/connectors.md"
PARTS = [
    ROOT / "MARKETING/research/_parts/metricool.md",
    ROOT / "MARKETING/research/_parts/business_suite.md",
    ROOT / "MARKETING/research/_parts/graph_api.md",
]
SOURCE_HEADERS = {"Quelle", "Quell URL", "Zugriff", "Zugriffsdatum", "Zitat"}
DATE = re.compile(r"^\d{2}\.\d{2}\.\d{4}$")


def _text():
    return DOC.read_text(encoding="utf-8")


def _section(text, heading):
    start = text.index(f"\n## {heading}\n")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def _prose():
    text = re.sub(r"https?://\S+", "", _text())
    text = re.sub(r'"[^"\n]*"', "", text)
    text = re.sub(r"„[^“\n]*“", "", text)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"^\|[-|]+\|$", "", text, flags=re.M)
    text = re.sub(r"^- ", "", text, flags=re.M)
    return text


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _tables(text):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            header = _cells(line)
            rows = []
            for row in lines[i + 2 :]:
                if not row.startswith("|"):
                    break
                rows.append(_cells(row))
            yield header, rows


def test_three_sections_and_short_summary():
    text = _text()
    for heading in ["Kurzfazit zur Kontoart", "Metricool", "Meta Business Suite", "Graph API"]:
        assert f"\n## {heading}\n" in text
    assert text.index("## Kurzfazit") < text.index("## Metricool")
    summary = _section(text, "Kurzfazit zur Kontoart").split("\n", 2)[2].strip()
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", summary) if s]
    assert 1 <= len(sentences) <= 6
    for ref in ["Abschnitt Metricool", "Abschnitt Graph API", "Abschnitt Meta Business Suite"]:
        assert ref in summary
    assert "(S1, S3" in summary


def test_part_tables_copied_unchanged():
    text = _text()
    for part in PARTS:
        for line in part.read_text(encoding="utf-8").splitlines():
            if line.startswith("|") and not line.startswith("|---"):
                assert line in text, f"{part.name}: {line}"


def test_no_status_upgraded():
    text = _text()
    for part in PARTS:
        part_text = part.read_text(encoding="utf-8")
        assert text.count("nicht verifiziert") >= part_text.count("nicht verifiziert")
    graph = (ROOT / "MARKETING/research/_parts/graph_api.md").read_text(encoding="utf-8")
    assert text.count("| verifiziert |") == graph.count("| verifiziert |")


def test_every_statement_sourced_or_marked():
    text = _text()
    tags = dict(re.findall(r"^- (S\d): https://\S+ .*Zugriff (\d{2}\.\d{2}\.\d{4})\)$", text, re.M))
    assert set(tags) == {"S1", "S2", "S3", "S4"}
    for header, rows in _tables(text):
        if "Zitat" not in header:
            continue
        for row in rows:
            cells = dict(zip(header, row))
            if "bewusst nicht erfasst" in row[1]:
                continue
            if "nicht verifiziert" in row:
                for key in SOURCE_HEADERS & set(cells):
                    assert cells[key] in ("", "nicht verifiziert"), row
                continue
            source = cells.get("Quelle") or cells.get("Quell URL")
            if source in tags:
                assert cells["Zitat"], row
            else:
                assert source.startswith("https://"), row
                assert DATE.match(cells["Zugriff"]), row
                assert cells["Zitat"], row


def test_no_dashes_as_punctuation():
    text = _prose()
    assert "—" not in text and "–" not in text
    assert not re.search(r"\s[-‐-―]\s", text)
    assert not re.search(r"[A-Za-zÄÖÜäöüß]-[A-Za-zÄÖÜäöüß]", text)


def test_no_claimed_test_runs():
    text = _text()
    assert not re.search(r"bestanden|passed|erfolgreich getestet|Testlauf (wurde )?durchgeführt", text, re.I)
    assert "Der Test wurde nicht ausgeführt" in text


def test_no_out_of_scope_topics():
    text = _text()
    for word in ["Etsy", "Pinterest", "Shop", "Versand", "Rabatt"]:
        assert word not in text
