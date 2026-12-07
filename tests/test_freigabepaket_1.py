import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT / "MARKETING" / "drafts"
DRAFT = DRAFTS / "freigabepaket_1.md"

DASHES = "-‐‑‒–—―"
FREIGABE = "Freigabe: ja / nein / Änderung"
HEADER = "textcheck ausstehend, folgt durch Runner mit freigegebener Shell"
ALLOWED_PRICES = {"350", "15", "20"}
RULE_IDS = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
]
# Words from the constraints patterns. Notes must avoid them; the copied
# texts in ```text blocks are exempt because they are the approved copy.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "intern", "preis", "euro", "liefer",
    "abschlag", "reduziert", "aktionspreis", "e mail", "marktplatz", "sylt",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def outside_text_blocks():
    return re.sub(r"```text\n.*?```", "", text(), flags=re.S)


def sections():
    return re.split(r"^## ", text(), flags=re.M)


def cards():
    return [s for s in sections() if s.startswith("Karte ")]


def card_texts(section):
    return re.findall(r"^```text\n(.*?)\n```", section, flags=re.M | re.S)


def source(name):
    return (DRAFTS / name).read_text(encoding="utf-8")


def expected_captions():
    out = {}
    for name in ["m2_captions_w1.md", "m2_captions_w2.md", "m2_captions_w3.md"]:
        for slot, cap in re.findall(
            r"^## Slot (\d+),[^\n]*\n\n\*\*Caption\*\*\n\n([^\n]+)\n", source(name), flags=re.M
        ):
            out[int(slot)] = cap
    return out


def expected_shots():
    rows = re.findall(
        r"^\| (\d+) \| (\d+) \| (\w+) \| ([^|]+?) \| (S\d) \|",
        source("m2_queue_plan.md"),
        flags=re.M,
    )
    return {int(slot): shot for slot, _w, _t, _f, shot in rows}


def expected_google():
    desc = re.search(r"^## Text\n\n([^\n]+)\n", source("google_beschreibung.md"), flags=re.M).group(1)
    products = []
    for section in re.split(r"^## Produkt ", source("google_produkte.md"), flags=re.M)[1:]:
        products.append(re.search(r"```\n([^\n]+)\n```", section).group(1))
    return desc, products


def card(n):
    for section in cards():
        if section.startswith(f"Karte {n}:"):
            return section
    raise AssertionError(f"card {n} missing")


def test_file_exists_and_is_utf8():
    assert DRAFT.exists()
    text()


def test_header_note_is_verbatim():
    assert HEADER in text()


def test_fifteen_cards_each_with_one_text_block_and_one_freigabe_line():
    assert len(cards()) == 15
    assert text().count(FREIGABE) == 15
    for section in cards():
        assert len(card_texts(section)) == 1, section[:60]
        assert section.count(FREIGABE) == 1, section[:60]


def test_instagram_cards_copy_captions_exactly():
    caps = expected_captions()
    assert sorted(caps) == list(range(1, 10))
    for n in range(1, 10):
        assert card_texts(card(n)) == [caps[n]], f"card {n}"


def test_google_cards_copy_sources_exactly():
    desc, products = expected_google()
    assert card_texts(card(10)) == [desc]
    assert card_texts(card(11)) == [products[0]]
    assert card_texts(card(12)) == [products[1]]
    assert card_texts(card(13)) == [products[2]]
    assert card_texts(card(14)) == ["nach Vereinbarung"]
    assert card_texts(card(15)) == ["Hamburg"]


def test_shot_ids_match_queue_plan():
    shots = expected_shots()
    assert len(shots) == 12
    for n in range(1, 10):
        assert f"Shot: {shots[n]}" in card(n), f"card {n}"
    assert "Shot: S3" in card(1)


def test_assumption_marks_on_card_14_and_becher_photo():
    assert "ASSUMPTION, owner to confirm" in card(14)
    assert "ASSUMPTION, owner to confirm" in card(12)
    assert "ASSUMPTION, owner to confirm" in card(13)
    assert text().count("ASSUMPTION") == 3


def test_caption_3_overlay_is_owner_check():
    assert "Owner Check" in card(3)
    assert "Overlay" in card(3)
    assert text().count("Owner Check") == 1


def test_dishwasher_question_on_becher_cards_only():
    for n in (12, 13):
        assert "Frage an Gwen" in card(n)
        assert "spülmaschinenfest" in card(n)
    assert text().count("Frage an Gwen") == 2


def test_collection_is_an_der_nordsee_not_sylt():
    assert "An der Nordsee" in text()
    assert "sylt" not in text().lower()


def test_no_dashes_anywhere():
    for ch in DASHES:
        assert ch not in text(), repr(ch)


def test_no_forbidden_terms_outside_text_blocks():
    lower = outside_text_blocks().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_only_allowed_prices():
    found = re.findall(r"(\d+)\s*(?:€|EUR)", text())
    assert found, "expected the 350 EUR price in card 7"
    assert set(found) <= ALLOWED_PRICES


def test_measurement_section_is_privacy_friendly():
    body = re.search(r"^## Messung\n(.*?)(?=^## )", text(), flags=re.M | re.S).group(1)
    for word in ["Metricool", "Insights", "unverified", "Speicherungen", "Antworten"]:
        assert word in body, word
    for word in ["Tracking Pixel", "Cookies", "personenbezogen"]:
        assert word in body, word


def test_rule_checks_named_by_id():
    for rid in RULE_IDS:
        assert f"{rid}: ok" in text(), rid


def test_handoff_marks_textcheck_unverified():
    assert "python MARKETING/tools/textcheck.py" in text()
    assert "unverified" in text()
