import re
from pathlib import Path

DRAFT = Path(__file__).resolve().parent.parent / "MARKETING" / "drafts" / "instagram_bio.md"

FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "die preise sind fest", "intern",
    "marktplatz", "lieferung", "liefere", "liefern",
]

DASHES = "-‐‑‒–—―"

ALLOWED_PRICES = {"350", "15", "20"}

RULE_IDS = [
    "no_private_address", "delivery_hamburg_only", "fixed_prices",
    "no_platform_automation", "external_publish", "ad_spend", "brand_voice",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def bio():
    m = re.search(r"^## Bio\n\n```text\n(.*?)```", text(), flags=re.M | re.S)
    assert m, "bio block missing"
    return m.group(1).rstrip("\n")


def test_bio_length_and_stated_count():
    b = bio()
    assert len(b) <= 150
    stated = re.search(r"(\d+) Zeichen mit Zeilenumbrüchen, (\d+) ohne", text())
    assert stated, "count line missing"
    assert int(stated.group(1)) == len(b)
    assert int(stated.group(2)) == len(b.replace("\n", ""))


def test_bio_names_hamburg_schilfgruen_and_collection():
    b = bio()
    for term in ["Hamburg", "Schilfgrün", "An der Nordsee"]:
        assert term in b, term


def test_bio_is_ich_and_du():
    b = bio()
    assert re.search(r"\bIch\b", b)
    assert re.search(r"\b(du|dir|dich|dein\w*)\b", b)


def test_bio_ends_with_message_call_to_action():
    last = bio().splitlines()[-1].lower()
    assert "schreib mir" in last
    assert re.search(r"\bdm\b|nachricht", last)
    assert "e mail" in last


def test_bio_has_no_address_digits_or_street_words():
    assert not re.search(r"\d", bio())
    assert not re.search(r"\b\w*(straße|strasse|str\.|weg|allee|platz|gasse|ring)\s*\d+\w?", text(), flags=re.I)


def test_bio_has_no_dashes_or_hyphens():
    for ch in DASHES:
        assert ch not in bio(), repr(ch)


def test_notes_use_dashes_only_as_list_markers():
    for line in text().splitlines():
        body = line[2:] if line.startswith("- ") else line
        for ch in DASHES:
            assert ch not in body, (line, repr(ch))


def test_bio_has_no_forbidden_terms():
    lower = bio().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_draft_has_no_forbidden_terms():
    lower = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_only_published_prices():
    prices = re.findall(r"(\d+)\s*(?:€|EUR|Euro)", text())
    assert set(prices) <= ALLOWED_PRICES


def test_name_and_link_fields():
    t = text()
    assert "Gwens Pottery Keramik Hamburg" in t
    assert "gwenspottery.de" in t


def test_only_internal_sources_cited():
    t = text()
    assert "http" not in t.lower()
    for src in ["MARKETING_PLAN.md", "AUDIT_INSTAGRAM.md", "KEYWORDS_LOKAL.md"]:
        assert src in t, src


def test_constraint_self_check_lists_every_rule_id():
    t = text()
    for rule in RULE_IDS:
        assert f"{rule}: ok" in t, rule
