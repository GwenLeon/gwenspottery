import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m2_captions_w3.md"
CALENDAR = ROOT / "MARKETING" / "drafts" / "m2_calendar.md"

FORBIDDEN = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "gutschein", "angebot", "olivgrün", "olive",
]
# Terms the calendar does not contain, so a caption must not invent them.
INVENTED_IN_CAPTIONS = ["sylt", "kollektion", "düne", "sturm", "immer wieder", "kaffee"]
DASHES = ["-", "–", "—"]
RULES = [
    "no_private_address", "delivery_hamburg_only", "fixed_prices",
    "no_platform_automation", "external_publish", "ad_spend", "brand_voice",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def body():
    return text().split("## Prüfung der Regeln")[0]


def posts():
    parts = re.split(r"^## Slot ", body(), flags=re.M)[1:]
    result = []
    for part in parts:
        caption = re.search(r"\*\*Caption\*\*\n\n(.+?)\n\n\*\*Hashtags\*\*", part, re.S).group(1)
        hashtags = re.search(r"\*\*Hashtags\*\*\n\n(.+?)\n\n\*\*Alt Text\*\*", part, re.S).group(1)
        alt = re.search(r"\*\*Alt Text\*\*\n\n(.+?)(?:\n\n|$)", part, re.S).group(1)
        result.append({"head": part.splitlines()[0], "caption": caption, "hashtags": hashtags, "alt": alt})
    return result


def calendar_week_three():
    week = re.split(r"^## Woche \d$", CALENDAR.read_text(encoding="utf-8"), flags=re.M)[3]
    return re.findall(r"^\d+\. Slot \d+\. (\w+)\. Format: ([^.]+)\.", week, flags=re.M)


def test_file_exists_and_mentions_hamburg():
    assert DRAFT.exists()
    assert "Hamburg" in text()


def test_three_posts_match_week_three():
    found = posts()
    assert len(found) == 3
    expected = calendar_week_three()
    assert len(expected) == 3
    for post, (day, fmt) in zip(found, expected):
        assert day in post["head"], post["head"]
        assert fmt in post["head"], post["head"]


def test_each_post_has_cta_hashtags_and_alt_text():
    for post in posts():
        assert "Schreib mir eine Nachricht" in post["caption"], post["head"]
        tags = re.findall(r"#\S+", post["hashtags"])
        assert 5 <= len(tags) <= 8, post["head"]
        assert post["alt"].strip(), post["head"]


def test_each_caption_names_hamburg_once_and_the_product():
    for post in posts():
        assert post["caption"].count("Hamburg") == 1, post["head"]
        assert "Keramik" in post["caption"] or "Geschirr" in post["caption"], post["head"]


def test_delivery_line_is_in_the_set_post():
    carousel = posts()[0]
    assert "persönlich geliefert in Hamburg" in carousel["caption"], carousel["head"]


def test_no_dashes_anywhere_in_drafts():
    for dash in DASHES:
        assert dash not in text(), repr(dash)


def test_no_forbidden_terms_anywhere_in_file():
    lowered = text().lower()
    for term in FORBIDDEN:
        assert term not in lowered, term


def test_captions_have_no_invented_facts():
    for post in posts():
        lowered = post["caption"].lower()
        for term in INVENTED_IN_CAPTIONS:
            assert term not in lowered, (post["head"], term)


def test_only_allowed_prices():
    prices = set(re.findall(r"(\d+)\s*(?:EUR|€)", text()))
    assert prices <= {"350", "15", "20"}
    assert "350 EUR" in posts()[0]["caption"]


def test_carousel_alt_describes_three_slides():
    alt = posts()[0]["alt"]
    for slide in ["Bild 1", "Bild 2", "Bild 3"]:
        assert slide in alt, slide
    assert "Sturmgrau" in alt
    assert "hellem Untergrund" not in alt


def test_rule_check_lists_every_rule_with_a_status():
    check = text().split("## Prüfung der Regeln")[1]
    for rule in RULES:
        assert re.search(rf"^{rule}: (ok|unverified)$", check, re.M), rule


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
