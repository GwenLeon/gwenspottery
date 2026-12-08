import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "google_posts.md"
SITE_INDEX = ROOT / "index.html"

LIMIT = 1500
ALLOWED_PRICES = {"350", "15", "20"}
PHONE = "+49 162 6425430"
ENQUIRY_CALL = "ruf unter +49 162 6425430 an"

# Terms from the owner's brief, checked in the post texts and the whole file
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "intern", "preis", "euro", "e mail",
]

RULE_IDS = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
    "forbidden_terms",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def posts():
    """Return one dict per '## Beitrag' section with its text block and notes."""
    sections = re.split(r"^## Beitrag ", text(), flags=re.M)[1:]
    result = []
    for section in sections:
        blocks = re.findall(r"^```\n(.*?)^```$", section, flags=re.M | re.S)
        assert len(blocks) == 1, "each post needs exactly one text block"
        result.append({
            "body": blocks[0].strip(),
            "section": section,
        })
    return result


def sentences(body):
    return [s for s in re.split(r"(?<=[.?!])\s+", body) if s]


def test_exactly_four_posts():
    assert len(posts()) == 4


def test_each_post_has_text_button_and_photo():
    for post in posts():
        section = post["section"]
        assert re.search(r"^Button: (Mehr erfahren, Link https://gwenspottery\.de|Anrufen, Nummer \+49 162 6425430)$", section, flags=re.M)
        photo = re.search(r"^Foto: (Bilder/\S+)$", section, flags=re.M)
        assert photo, "photo placeholder missing"
        assert (ROOT / photo.group(1)).is_file(), photo.group(1)


def test_character_count_within_limit_and_stated():
    for post in posts():
        body = post["body"]
        assert len(body) <= LIMIT
        stated = re.search(r"Zeichenzahl des Textes: (\d+) Zeichen", post["section"])
        assert stated, "count line missing"
        assert int(stated.group(1)) == len(body), len(body)


def test_two_to_four_sentences_per_post():
    for post in posts():
        count = len(sentences(post["body"]))
        assert 2 <= count <= 4, count


def test_enquiry_call_to_action_with_published_channels():
    for post in posts():
        body = post["body"]
        assert ENQUIRY_CALL in body
        assert "info@gwenspottery.de" in body
        assert "@gwenspottery_official" in body


def test_phone_number_is_published_on_site():
    assert PHONE in SITE_INDEX.read_text(encoding="utf-8")


def test_only_allowed_prices():
    for post in posts():
        found = set(re.findall(r"(\d+)\s*€", post["body"]))
        assert found <= ALLOWED_PRICES, found
    all_bodies = " ".join(post["body"] for post in posts())
    assert "350 €" in all_bodies
    assert "15 €" in all_bodies
    assert "20 €" in all_bodies


def test_no_dashes_or_hyphens_in_post_texts():
    for post in posts():
        body = post["body"]
        for ch in "-‐‑‒–—―":
            assert ch not in body, repr(ch)


def test_ich_and_du_voice_in_each_post():
    for post in posts():
        body = post["body"]
        assert re.search(r"^(Ich|Meine)\b|\. (Ich|Meine)\b", body, flags=re.M), body
        assert re.search(r"\b(du|dir|dich|dein|deinem|deine)\b", body, flags=re.I), body
        assert not re.search(r"\b(Ihnen|Ihre[mnrs]?|Ihr)\b", body), body


def test_post_texts_avoid_forbidden_terms():
    for post in posts():
        lower = post["body"].lower()
        for term in FORBIDDEN_TERMS:
            assert term not in lower, term


def test_whole_file_avoids_forbidden_terms():
    lower = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_schilfgruen_used_in_posts():
    bodies = [post["body"] for post in posts()]
    assert sum("Schilfgrün" in body for body in bodies) >= 3


def test_measurement_block_per_post():
    for post in posts():
        assert "Messung:" in post["section"]
        assert "Insights" in post["section"]
        assert "Keine Namen" in post["section"]


def test_self_check_lists_rule_ids():
    t = text()
    for rule in RULE_IDS:
        assert f"{rule}: ok" in t, rule
