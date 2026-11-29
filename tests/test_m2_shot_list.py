import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m2_shot_list.md"

# Same term list as tests/test_google_posts.py, used here as a stand-in
# until constraints.yaml is found in this worktree
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "intern", "preis", "euro", "e mail",
]

SHOTS = ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]
TOPICS = ["Frühstück", "Tee", "Drehen", "Glasur", "Verpacken", "16 Teilen", "Becher"]
BRAND_COLOURS = ["Schilfgrün", "Dünensand", "Sturmgrau", "Wattbraun", "Schaumweiß"]


def text():
    return DRAFT.read_text(encoding="utf-8")


def shot_sections():
    parts = re.split(r"^## (S\d+) ", text(), flags=re.M)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}


def test_file_exists_and_is_utf8():
    assert DRAFT.exists()
    text()


def test_shots_s1_to_s7_in_order():
    assert list(shot_sections()) == SHOTS


def test_all_six_topics_are_covered():
    body = text()
    for topic in TOPICS:
        assert topic in body, topic


def test_each_shot_has_length_or_photo_count_framing_and_light():
    for shot_id, section in shot_sections().items():
        assert "Länge oder Fotos" in section, shot_id
        assert "Bildausschnitt" in section, shot_id
        assert "**Licht**" in section, shot_id


def test_each_shot_has_brand_props_and_phone_tip():
    for shot_id, section in shot_sections().items():
        assert "Requisiten in den Markenfarben" in section, shot_id
        assert "Handy Tipp" in section, shot_id
        assert any(colour in section for colour in BRAND_COLOURS), shot_id


def test_privacy_section_is_present():
    body = text()
    assert "## Datenschutz zuerst" in body
    assert "Hausnummer" in body


def test_no_internal_qa_section():
    assert "Prüfung" not in text()


def test_no_dashes_as_punctuation():
    for dash in ["-", "–", "—"]:
        assert dash not in text(), repr(dash)


def test_no_forbidden_terms():
    lowered = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lowered, term


def test_no_currency_symbols():
    body = text()
    assert "€" not in body
    assert "EUR" not in body


def test_delivery_wording_is_hamburg_only():
    assert "Persönlich geliefert in Hamburg" in text()
