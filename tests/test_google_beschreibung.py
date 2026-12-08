import re
from pathlib import Path

DRAFT = Path(__file__).resolve().parent.parent / "MARKETING" / "drafts" / "google_beschreibung.md"

LIMIT = 750

FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "prozent auf", "gutschein", "gutscheincode",
    "reduziert", "aktionspreis", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "intern", "preis", "€", "euro",
]

RULE_IDS = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
]

SERVICE_AREA_NOTE = (
    "Hinweis: Im Google Unternehmensprofil ist das Einzugsgebiet noch auf ganz "
    "Deutschland eingestellt. Es muss auf Hamburg begrenzt werden. Diese Änderung "
    "ist eine eigene Human Gate Karte für Gwen und nicht Teil dieser Aufgabe."
)


def text():
    return DRAFT.read_text(encoding="utf-8")


def description():
    match = re.search(r"^## Text\n\n(.*?)\n\nZeichenzahl: \d+$", text(), flags=re.M | re.S)
    assert match, "Text section or count line missing"
    return match.group(1).strip()


def test_description_within_limit_and_count_stated():
    desc = description()
    assert len(desc) <= LIMIT
    stated = re.search(r"^Zeichenzahl: (\d+)$", text(), flags=re.M)
    assert stated, "count line missing"
    assert int(stated.group(1)) == len(desc)


def test_required_facts_present():
    desc = description()
    for term in [
        "Hamburg",
        "Schilfgrün",
        "Unikat",
        "spülmaschinengeeignet",
        "mikrowellengeeignet",
        "persönlich geliefert nur in Hamburg",
        "Info@gwenspottery.de",
        "Mail",
        "Telefon",
        "Instagram Nachricht",
    ]:
        assert term in desc, term


def test_ich_form_only():
    desc = description()
    assert desc.startswith("Ich bin Gwen")
    assert " Sie " not in desc
    assert "erreichen Sie" not in text()


def test_no_forbidden_terms_in_file():
    lower = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_no_prices_or_digits_in_description():
    assert not re.search(r"\d", description())


def test_no_dashes_or_hyphens_in_file():
    for ch in "-‐‑‒–—―":
        assert ch not in text(), repr(ch)


def test_service_area_note_exact():
    assert SERVICE_AREA_NOTE in text()
    assert "Human Gate" in text()


def test_self_check_lists_rule_ids():
    t = text()
    for rule in RULE_IDS:
        assert f"{rule}: ok" in t, rule
