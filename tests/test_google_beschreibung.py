import re
from pathlib import Path

DRAFT = Path(__file__).resolve().parent.parent / "MARKETING" / "drafts" / "google_beschreibung.md"

LIMIT = 750

FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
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


def text():
    return DRAFT.read_text(encoding="utf-8")


def description():
    blocks = re.findall(r"^```\n(.*?)^```$", text(), flags=re.M | re.S)
    assert len(blocks) == 1
    return blocks[0].strip()


def test_description_within_limit_and_count_stated():
    desc = description()
    assert len(desc) <= LIMIT
    stated = re.search(r"Zeichenzahl des Textes: (\d+) Zeichen", text())
    assert stated, "count line missing"
    assert int(stated.group(1)) == len(desc)


def test_required_facts_present():
    desc = description()
    for term in [
        "Hamburg",
        "Schilfgrün",
        "An der Nordsee",
        "Unikat",
        "spülmaschinenfest",
        "mikrowellenfest",
        "persönlich in Hamburg",
        "Info@gwenspottery.de",
        "E Mail",
        "telefonisch",
        "Instagram",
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


def test_no_prices_in_description():
    assert not re.search(r"\d", description())


def test_no_dashes_or_hyphens_in_file():
    for ch in "-‐‑‒–—―":
        assert ch not in text(), repr(ch)


def test_service_area_note_present():
    t = text()
    assert "Einzugsbereich" in t
    assert "auf Hamburg verkleinert" in t
    assert "Human Gate" in t


def test_self_check_lists_rule_ids():
    t = text()
    for rule in RULE_IDS:
        assert f"{rule}: ok" in t, rule
