import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m4_bewertungsanfrage.md"

PLACEHOLDER = "[Link zum Google Profil]"

# Source: copied from tests/test_m2_queue_plan.py (FORBIDDEN_TERMS).
# constraints.yaml is not in the worktree, so this list stands in for it.
# "liefer" is left out on purpose: the delivery rule prescribes the phrase
# "persönlich geliefert in Hamburg", so the word itself must be allowed.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "preis",
]

# Incentive and explicit review words. The messages must not contain these.
INCENTIVE_AND_REVIEW_TERMS = [
    "geschenk", "bonus", "zugabe", "prämie", "verlos", "gratis", "kostenlos",
    "vorteil", "anreiz", "bewert", "rezension", "stern",
]

DASHES = re.compile(r"[-–—]")
EURO = re.compile(r"(\d+)\s*(?:€|EUR)")
ALLOWED_PRICES = {"350", "15", "20"}


def text():
    return DRAFT.read_text(encoding="utf-8")


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def main_message():
    return section("Hauptnachricht")


def follow_up():
    return section("Nachfassen")


def test_file_is_utf8():
    text()


def test_main_message_and_follow_up_have_placeholder():
    assert main_message().count(PLACEHOLDER) == 1
    assert follow_up().count(PLACEHOLDER) == 1


def test_placeholder_sits_in_own_optional_paragraph():
    for block in (main_message(), follow_up()):
        paragraphs = [p for p in block.split("\n\n") if PLACEHOLDER in p]
        assert len(paragraphs) == 1
        assert "?" not in paragraphs[0]
        assert "optional" in paragraphs[0] or "Wenn Sie mögen" in paragraphs[0]


def test_messages_have_no_incentive_or_review_words():
    for block in (main_message(), follow_up()):
        lowered = block.lower()
        for term in INCENTIVE_AND_REVIEW_TERMS:
            assert term not in lowered, term


def test_messages_have_no_dashes():
    for block in (main_message(), follow_up()):
        assert not DASHES.search(block)


def test_whole_file_has_no_dashes():
    # Inline code spans hold CLI flags such as "-k", which are syntax, not punctuation.
    prose_only = re.sub(r"`[^`]*`", "", text())
    assert not DASHES.search(prose_only)


def test_no_forbidden_terms_anywhere_in_file():
    lowered = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lowered, term


def test_only_allowed_prices_in_file():
    for amount in EURO.findall(text()):
        assert amount in ALLOWED_PRICES, amount


def test_owner_card_names_gwen_and_selection():
    body = section("Owner Karte")
    assert "Gwen" in body
    assert "3 bis 5" in body
    assert "selbst" in body
    assert "to be assigned" in body


def test_measurement_section_is_manual_and_privacy_friendly():
    body = section("Messung")
    assert "manuell" in body
    assert "Tracking Pixel" in body
    assert "Dritt" in body
    assert "Hauptnachricht" in body
    assert "Nachfassen" in body


def test_checks_name_rule_ids():
    body = section("Prüfungen")
    for rule in [
        "review_ask: ok",
        "incentive: ok",
        "fixed_prices: ok",
        "delivery_hamburg_only: ok",
        "no_private_address: ok",
        "no_platform_automation: ok",
        "external_publish: ok",
        "ad_spend: ok",
        "brand_voice: ok",
        "channel_rules: ok",
    ]:
        assert rule in body, rule


def test_messages_use_ich_form_and_sie_address():
    for block in (main_message(), follow_up()):
        assert re.search(r"\bich\b|\bIch\b", block)
        assert re.search(r"\bSie\b", block)
