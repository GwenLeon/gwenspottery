import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PART = ROOT / "MARKETING/research/_parts/graph_api.md"
SOURCE_PREFIX = "https://developers.facebook.com/"
ACCESS = "30.11.2026"


def read():
    return PART.read_text(encoding="utf-8")


def rows():
    return {
        cells[0]: cells
        for cells in (
            [c.strip() for c in line.strip().strip("|").split("|")]
            for line in read().splitlines()
            if re.match(r"\|\s*G\d+\s*\|", line)
        )
    }


def hint(nr):
    text = read()
    section = text[text.index("## Hinweise G4 und G16"):]
    m = re.search(rf"^{nr}: (.*)$", section, re.M)
    assert m, nr
    return m.group(1)


def test_every_claim_is_sourced_or_marked_unverified():
    for nr, cells in rows().items():
        assert len(cells) == 6, cells
        source, access, quote, status = cells[2], cells[3], cells[4], cells[5]
        if status == "nicht verifiziert":
            assert source == "" and access == "" and quote == "", cells
        else:
            assert status == "verifiziert", cells
            assert source.startswith(SOURCE_PREFIX), cells
            assert access == ACCESS, cells
            assert re.fullmatch(r"[\"„“].+[\"“”]", quote), cells


def test_every_claim_is_sourced_or_marked_unverified_g4_g16_topics():
    r = rows()
    assert r["G4"][1].startswith("Foto Parameter:")
    assert r["G16"][1].startswith("media_publish:")
    assert r["G8"][1].startswith("Stories:")
    assert "G17" not in r


def test_every_claim_is_sourced_or_marked_unverified_hints_match_status():
    r = rows()
    for nr in ["G4", "G16"]:
        text = hint(nr)
        if r[nr][5] == "nicht verifiziert":
            assert "fehlt" in text, text
        else:
            assert "fehlt" not in text and "offen" not in text, text


def test_every_claim_is_sourced_or_marked_unverified_no_unopened_urls():
    text = read()
    r = rows()
    for nr, u in [("G4", "U2"), ("G16", "U3")]:
        if r[nr][5] == "nicht verifiziert":
            assert re.search(rf"^\| {u} \| \|$", text, re.M), u
