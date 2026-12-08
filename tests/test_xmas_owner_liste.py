"""Prüft MARKETING/drafts/weihnachten_owner_liste.md.

Nur Eingaben von Gwen: Offene Fragen, Material, Zugänge, Freigaben.
Die Fehlertests schreiben eine kaputte Kopie nach tmp_path und prüfen,
dass die Prüfung dann fehlschlägt.
"""

import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "MARKETING" / "drafts" / "weihnachten_owner_liste.md"

SECTIONS = ["Offene Fragen", "Material", "Zugänge", "Freigaben"]
QUESTION_TOPICS = [
    "Netzwerke",
    "Zeitaufwand",
    "Posthäufigkeit",
    "Budget",
    "Fotos",
    "Aktionen",
    "Übergabetermin",
]
PRICE_WHITELIST = {"350", "15", "20"}
PRICE_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:€|EUR)")
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "liefer", "preis",
]
DASHES = ["-", "–", "—"]
DATE_RE = r"(\d{2}\.\d{2}\.\d{4})"


def read_doc(path=DOC):
    return path.read_text(encoding="utf-8")


def section(text, title):
    match = re.search(
        rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)",
        text,
        flags=re.M | re.S,
    )
    assert match, f"Abschnitt fehlt: {title}"
    return match.group(1)


def numbered_lines(block):
    return [line for line in block.splitlines() if re.match(r"^\d+\. ", line)]


def parse_date(value):
    return datetime.strptime(value, "%d.%m.%Y")


def check_deadlines(text):
    """Gibt Zeilen zurück, deren Frist nach dem Verwendungstag liegt."""
    bad = []
    for title in ["Material", "Zugänge"]:
        for line in numbered_lines(section(text, title)):
            bis = re.search(r"bis wann: " + DATE_RE, line)
            wofuer = re.search(r"wofür: .*?\bab " + DATE_RE, line)
            if not bis or not wofuer:
                bad.append(line)
                continue
            if parse_date(bis.group(1)) > parse_date(wofuer.group(1)):
                bad.append(line)
    return bad


# --- Prüfungen am echten Dokument -------------------------------------------

def test_sections_present():
    text = read_doc()
    for title in SECTIONS:
        assert re.search(rf"^## {re.escape(title)}\s*$", text, re.M), title


def test_open_questions_are_numbered_and_cover_topics():
    questions = numbered_lines(section(read_doc(), "Offene Fragen"))
    joined = "\n".join(questions)
    assert len(questions) >= 7
    for topic in QUESTION_TOPICS:
        assert topic in joined, f"Frage fehlt: {topic}"


def test_material_and_access_items_have_deadline_and_purpose():
    text = read_doc()
    for title in ["Material", "Zugänge"]:
        items = numbered_lines(section(text, title))
        assert items, f"Keine Punkte in {title}"
        for line in items:
            assert "bis wann:" in line, line
            assert "wofür:" in line, line


def test_deadline_is_on_or_before_use_date():
    assert check_deadlines(read_doc()) == []


def test_budget_only_as_question_three():
    text = read_doc()
    for line in text.splitlines():
        if re.search(r"budget|anzeige", line, re.I):
            assert line.startswith("3. Budget:"), line


def test_budget_question_is_not_a_decision():
    text = read_doc()
    assert "3. Budget:" in text
    assert "Ich entscheide" not in text
    assert "wir buchen" not in text.lower()


def test_no_dashes_anywhere():
    text = read_doc()
    for dash in DASHES:
        assert dash not in text, f"Bindestrich oder Strich gefunden: {dash!r}"


def test_forbidden_terms_absent():
    lowered = read_doc().lower()
    found = [term for term in FORBIDDEN_TERMS if term in lowered]
    assert not found, "Verbotene Begriffe: " + ", ".join(found)


def test_only_whitelisted_prices():
    prices = {m.group(1) for m in PRICE_RE.finditer(read_doc())}
    assert prices <= PRICE_WHITELIST, prices


def test_du_form():
    text = read_doc()
    assert not re.search(r"\b(Sie|Ihnen|Ihr|Ihre)\b", text)
    assert re.search(r"\bdu\b", text)


def test_deadlines_marked_as_proposals():
    intro = read_doc().split("## Offene Fragen")[0]
    assert "Vorschlag" in intro or "Vorschläge" in intro


# --- Fehlertests: kaputte Kopien müssen durchfallen -------------------------

def test_detects_missing_section(tmp_path):
    broken = tmp_path / "liste.md"
    broken.write_text(read_doc().replace("## Freigaben", "## Sonstiges"), encoding="utf-8")
    text = read_doc(broken)
    try:
        section(text, "Freigaben")
    except AssertionError:
        return
    raise AssertionError("Fehlender Abschnitt wurde nicht erkannt")


def test_detects_deadline_after_use_date(tmp_path):
    broken = tmp_path / "liste.md"
    text = read_doc().replace("bis wann: 11.12.2026. wofür: Google Produkte ab 14.12.2026.",
                              "bis wann: 20.12.2026. wofür: Google Produkte ab 14.12.2026.")
    broken.write_text(text, encoding="utf-8")
    assert check_deadlines(read_doc(broken)), "Frist nach Verwendungstag nicht erkannt"


def test_detects_budget_decision_outside_question(tmp_path):
    broken = tmp_path / "liste.md"
    text = read_doc() + "\nDas Budget bestimmst du.\n"
    broken.write_text(text, encoding="utf-8")
    hits = [l for l in read_doc(broken).splitlines()
            if re.search(r"budget|anzeige", l, re.I) and not l.startswith("3. Budget:")]
    assert hits, "Budgetaussage außerhalb Frage 3 nicht erkannt"
