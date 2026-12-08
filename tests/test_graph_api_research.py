import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PART = ROOT / "MARKETING/research/_parts/graph_api.md"
SOURCE = "https://developers.facebook.com/docs/instagram-platform/content-publishing"
ACCESS = "01.12.2026"


def read():
    return PART.read_text(encoding="utf-8")


def rows():
    return {
        cells[0]: cells
        for cells in (
            [c.strip() for c in line.strip().strip("|").split("|")]
            for line in read().splitlines()
            if re.match(r"\|\s*(G|E|P|L)\d+\s*\|", line)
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
            assert source == SOURCE, cells
            assert access == ACCESS, cells
            assert re.fullmatch(r"„[^„“]+“", quote), cells


def test_required_questions_are_answered():
    r = rows()
    for nr in ["G1", "G2", "G3", "G5", "G6", "G8", "E1", "E2", "P1", "P2", "L100", "L50"]:
        assert nr in r, nr
    assert "20" in r["G3"][4]
    assert "100" in r["G6"][4] and "24" in r["G6"][4]
    assert "professional account" in r["G5"][4]
    assert "STORIES" in r["G8"][4]
    assert "media_product_type" in r["E1"][4]


def test_unconfirmed_claims_stay_unverified():
    r = rows()
    for nr in ["G4", "G16", "E2", "E3", "P1", "L50"]:
        assert r[nr][5] == "nicht verifiziert", nr


def test_hints_match_status():
    r = rows()
    for nr in ["G4", "G16"]:
        text = hint(nr)
        if r[nr][5] == "nicht verifiziert":
            assert "fehlt" in text, text
        else:
            assert "fehlt" not in text and "offen" not in text, text


def test_no_unopened_urls():
    text = read()
    r = rows()
    for nr, u in [("G4", "U2"), ("G16", "U3")]:
        if r[nr][5] == "nicht verifiziert":
            assert re.search(rf"^\| {u} \| \|$", text, re.M), u
