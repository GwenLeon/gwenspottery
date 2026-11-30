import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m3_anzeige.md"

# Source: copied from tests/test_m4_bewertungsanfrage.py (FORBIDDEN_TERMS).
# constraints.yaml is not in the worktree, so this list stands in for it.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "preis",
]

DASHES = re.compile(r"[-–—]")
EURO = re.compile(r"(\d+)\s*(?:€|EUR)")
VARIANT = re.compile(r"Variante ([AB]) \((\d+) Zeichen\):\n\n> (.+)\n")
RULE_IDS = [
    "brand_voice", "fixed_prices", "delivery_hamburg_only", "ad_spend",
    "no_private_address",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def variants():
    found = {m.group(1): (int(m.group(2)), m.group(3)) for m in VARIANT.finditer(text())}
    assert set(found) == {"A", "B"}
    return found


def test_settings_are_stated():
    body = text()
    for phrase in [
        "10 EUR Gesamtbudget, Laufzeit 7 Tage",
        "Hamburg plus 25 km",
        "28 bis 60",
        "Nachrichten",
        "nur Instagram",
        "pausiert angelegt",
        "9 Beiträge",
    ]:
        assert phrase in body, phrase


def test_no_per_day_amount():
    assert "pro tag" not in text().lower()


def test_variant_counts_match_len():
    for name, (stated, ad) in variants().items():
        assert len(ad) == stated, (name, len(ad), stated)
        assert len(ad) <= 125, name


def test_variants_use_ich_and_du_without_dashes():
    for name, (_, ad) in variants().items():
        assert not DASHES.search(ad), name
        assert re.search(r"\bIch\b", ad), name
        assert "Schreib mir" in ad, name


def test_only_350_in_ad_texts():
    for name, (_, ad) in variants().items():
        assert set(EURO.findall(ad)) <= {"350"}, name


def test_only_budget_and_set_amounts_in_file():
    assert set(EURO.findall(text())) <= {"10", "350"}


def test_no_dashes_in_file():
    assert not DASHES.search(text())


def test_no_forbidden_terms():
    body = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in body, term


def test_delivery_phrase_names_hamburg():
    body = text().lower()
    if "geliefert" in body:
        assert "geliefert in hamburg" in body


def test_boost_note_names_calendar_slot():
    note = section("Welcher Beitrag verstärkt wird")
    assert "Slot 7" in note
    assert "m2_calendar.md" in note


def test_owner_card_has_exact_ad_texts():
    card = section("Karte für Gwen")
    for _, ad in variants().values():
        assert ad in card
    assert "10 EUR Gesamtbudget, Laufzeit 7 Tage" in card


def test_rule_checks_name_each_id_and_are_honest():
    checks = section("Prüfung der Regeln")
    for rule in RULE_IDS:
        line = next(l for l in checks.splitlines() if f"{rule}:" in l)
        # A rule may only be ok if the line states the command that was run.
        if f"{rule}: ok" in line:
            assert "pytest" in line, rule
