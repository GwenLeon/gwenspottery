"""Prüft MARKETING/research/weihnachten_bestand.md.

Die Prüfungen laufen am Text der Datei. Die Fehlertests schreiben eine
kaputte Kopie nach tmp_path und prüfen, dass die Prüfung dann fehlschlägt.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "MARKETING" / "research" / "weihnachten_bestand.md"

OWNER_STEPS = ["Business Konto", "Facebook Seite", "Metricool", "Fotos"]
PRICE_WHITELIST = {"350", "15", "20"}
PRICE_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:€|EUR)")
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "liefer", "preis",
]


def read_doc():
    return DOC.read_text(encoding="utf-8")


def section(text, title):
    match = re.search(
        rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)",
        text,
        flags=re.M | re.S,
    )
    assert match, f"Abschnitt fehlt: {title}"
    return match.group(1)


def table_paths(text):
    paths = []
    for line in section(text, "Tabelle").splitlines():
        if not line.startswith("|"):
            continue
        first_cell = line.strip().strip("|").split("|")[0]
        match = re.search(r"`([^`]+)`", first_cell)
        if match:
            paths.append(match.group(1))
    return paths


def assert_paths_exist(text, root):
    paths = table_paths(text)
    assert paths, "Tabelle enthält keine Pfade"
    missing = [p for p in paths if not (root / p).exists()]
    assert not missing, "Pfad fehlt: " + ", ".join(missing)


RATINGS = {"ja", "angepasst", "nein"}
REQUIRED_FILES = [
    "MARKETING/MARKETING_PLAN.md",
    "MARKETING/drafts/m2_calendar.md",
    "MARKETING/drafts/m2_captions_w1.md",
    "MARKETING/drafts/m2_captions_w2.md",
    "MARKETING/drafts/m2_captions_w3.md",
    "MARKETING/drafts/m2_captions_w4.md",
    "MARKETING/drafts/m2_shot_list.md",
    "MARKETING/drafts/google_posts.md",
    "MARKETING/drafts/owner_setup/01_accounts_google.md",
    "MARKETING/drafts/owner_setup/03_material.md",
]


def table_rows(text):
    rows = []
    for line in section(text, "Tabelle").splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append(cells)
    return rows


def assert_ratings(text):
    rows = table_rows(text)
    assert rows, "Tabelle enthält keine Zeilen"
    for cells in rows:
        assert len(cells) == 4, f"Zeile braucht vier Spalten: {cells[0]}"
        assert cells[2] in RATINGS, f"Einstufung ungültig in {cells[0]}: {cells[2]}"


def assert_required_files(text):
    listed = set(table_paths(text))
    missing = [p for p in REQUIRED_FILES if p not in listed]
    assert not missing, "Datei nicht gesichtet: " + ", ".join(missing)


def assert_owner_steps(text):
    lines = [
        line
        for line in section(text, "Offene Owner Schritte").splitlines()
        if line.startswith("- ")
    ]
    for step in OWNER_STEPS:
        hits = [line for line in lines if line.startswith(f"- {step}")]
        assert len(hits) == 1, f"Owner Schritt fehlt oder ist doppelt: {step}"


def assert_price_whitelist(text):
    found = {m.group(1) for m in PRICE_RE.finditer(text)}
    not_allowed = sorted(found - PRICE_WHITELIST)
    assert not not_allowed, "Betrag nicht erlaubt: " + ", ".join(not_allowed)


def assert_no_ten(text):
    assert not re.search(r"(?<!\d)10\s*(?:EUR|€)", text), "Betrag 10 EUR oder 10 € gefunden"


def assert_no_dashes(text):
    assert not re.search("[—–]", text), "Gedankenstrich gefunden"
    for number, line in enumerate(text.splitlines(), 1):
        body = line.lstrip()
        if body.startswith("- "):
            body = body[2:]
        # Inline Code wie Karten IDs ist kein Fließtext.
        body = re.sub(r"`[^`]*`", " ", body)
        # URLs, Pfade und E Mail Adressen sind keine Satzzeichen.
        words = [w for w in body.split() if "/" not in w and "@" not in w]
        joined = " ".join(words)
        assert not re.search(r"(?<=\w)-(?=\w)", joined), f"Bindestrich in Zeile {number}"
        assert not re.search(r"(?:^|\s)-(?=\s|$)", joined), f"Gedankenstrich in Zeile {number}"


def assert_no_forbidden_terms(text):
    lowered = text.lower()
    found = [term for term in FORBIDDEN_TERMS if term in lowered]
    assert not found, "Verbotener Begriff gefunden: " + ", ".join(found)


# Prüfungen am echten Dokument

def test_paths_exist():
    assert_paths_exist(read_doc(), ROOT)


def test_owner_steps_in_section():
    assert_owner_steps(read_doc())


def test_paths_and_owner_steps():
    text = read_doc()
    assert_paths_exist(text, ROOT)
    assert_owner_steps(text)
    # Fehlerfälle: ein fehlender Owner Schritt und ein fehlender Pfad lassen die Prüfung fehlschlagen.
    no_fotos = "\n".join(line for line in text.splitlines() if not line.startswith("- Fotos")) + "\n"
    with pytest.raises(AssertionError, match="Fotos"):
        assert_owner_steps(no_fotos)
    broken_path = text.replace("`MARKETING/drafts/faq.md`", "`MARKETING/drafts/fehlt.md`", 1)
    assert broken_path != text
    with pytest.raises(AssertionError, match=re.escape("fehlt.md")):
        assert_paths_exist(broken_path, ROOT)


def test_no_ten_euro():
    assert_no_ten(read_doc())


def test_no_dashes():
    assert_no_dashes(read_doc())


def test_price_whitelist():
    text = read_doc()
    assert_price_whitelist(text)
    assert_price_whitelist("Set 350 EUR, Becher 15 € und 20 EUR")
    with pytest.raises(AssertionError, match=re.escape("25")):
        assert_price_whitelist("Set 25 EUR")


def test_no_forbidden_terms():
    assert_no_forbidden_terms(read_doc())


def test_dash_check_ignores_urls_and_bullets():
    assert_no_dashes("- Punkt\nhttps://metricool.com/schedule-instagram-carousel/")
    with pytest.raises(AssertionError, match="Gedankenstrich"):
        assert_no_dashes("Set — fein")
    with pytest.raises(AssertionError, match="Bindestrich"):
        assert_no_dashes("Der Owner-Schritt")


def test_dash_check_ignores_inline_code():
    assert_no_dashes("Die Karte `m3-m4-rv-parked-pytest-c2` ist geparkt.")
    with pytest.raises(AssertionError, match="Bindestrich"):
        assert_no_dashes("Die Karte m3-m4-rv-parked-pytest-c2 ist geparkt.")
    with pytest.raises(AssertionError, match="Bindestrich"):
        assert_no_dashes("Die `Karte` ist ein Owner-Schritt.")


CARD_ID = "m3-m4-rv-parked-pytest-c2"


def assert_open_points(text):
    body = section(text, "Offene Punkte").strip()
    assert body, "Abschnitt Offene Punkte ist leer"
    assert "\n" not in body, "Offene Punkte braucht genau einen Satz"
    prose = re.sub(r"`[^`]*`", "", body)
    ends = re.findall(r"[.!?](?=\s|$)", prose)
    assert len(ends) == 1 and prose.rstrip().endswith((".", "!", "?")), (
        "Offene Punkte braucht genau einen Satz"
    )
    assert "Testlauf" in body and "Commit" in body, "Testlauf und Commit fehlen"
    assert "offen" in body, "Status offen fehlt"
    assert f"`{CARD_ID}`" in body, "Karten ID fehlt"
    assert "(" not in prose and ")" not in prose, "Klammern in Offene Punkte"
    assert_no_dashes(body)


def test_open_points_one_sentence():
    text = read_doc()
    assert CARD_ID in section(text, "Offene Punkte")
    assert_open_points(text)
    two = text.replace(
        f"`{CARD_ID}` nach.", f"`{CARD_ID}` nach. Mehr folgt.", 1
    )
    assert two != text
    with pytest.raises(AssertionError, match="genau einen Satz"):
        assert_open_points(two)
    no_id = text.replace(f"`{CARD_ID}`", "Karte", 1)
    with pytest.raises(AssertionError, match="Karten ID"):
        assert_open_points(no_id)


def test_ratings_valid():
    text = read_doc()
    assert_ratings(text)
    broken = text.replace("| angepasst |", "| mit Anpassung |", 1)
    assert broken != text
    with pytest.raises(AssertionError, match="Einstufung ungültig"):
        assert_ratings(broken)


def test_required_files_listed():
    text = read_doc()
    assert_required_files(text)
    broken = text.replace("`MARKETING/MARKETING_PLAN.md`", "`MARKETING/anders.md`", 1)
    assert broken != text
    with pytest.raises(AssertionError, match="MARKETING_PLAN"):
        assert_required_files(broken)


# Fehlertests mit tmp_path

def test_missing_path_fails(tmp_path):
    doc = tmp_path / "weihnachten_bestand.md"
    doc.write_text(
        "## Tabelle\n\n"
        "| Pfad | Inhalt | Eignung |\n"
        "|---|---|---|\n"
        "| `MARKETING/drafts/fehlt.md` | Test | ja |\n",
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match=re.escape("fehlt.md")):
        assert_paths_exist(doc.read_text(encoding="utf-8"), tmp_path)


def test_missing_owner_step_fails(tmp_path):
    lines = read_doc().splitlines()
    broken = [line for line in lines if not line.startswith("- Fotos")]
    doc = tmp_path / "weihnachten_bestand.md"
    doc.write_text("\n".join(broken) + "\n", encoding="utf-8")
    with pytest.raises(AssertionError, match=re.escape("Fotos")):
        assert_owner_steps(doc.read_text(encoding="utf-8"))
