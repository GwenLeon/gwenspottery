import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m2_captions_w4.md"
DRAFT_W1 = ROOT / "MARKETING" / "drafts" / "m2_captions_w1.md"
DRAFT_W2 = ROOT / "MARKETING" / "drafts" / "m2_captions_w2.md"
CALENDAR = ROOT / "MARKETING" / "drafts" / "m2_calendar.md"

FORBIDDEN_IN_CAPTIONS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "gutschein", "angebot", "olivgrün", "olive",
]
# Terms the calendar does not contain, so a caption must not invent them.
INVENTED_IN_CAPTIONS = ["sylt", "kollektion", "düne", "sturm", "immer wieder", "kaffee"]


def text():
    return DRAFT.read_text(encoding="utf-8")


def body():
    return text().split("## Prüfung der Regeln")[0]


def posts(source=None):
    source = source if source is not None else body()
    parts = re.split(r"^## Slot ", source, flags=re.M)[1:]
    result = []
    for part in parts:
        caption = re.search(r"\*\*Caption\*\*\n\n(.+?)\n\n\*\*Hashtags\*\*", part, re.S).group(1)
        hashtags = re.search(r"\*\*Hashtags\*\*\n\n(.+?)\n\n\*\*Alt Text\*\*", part, re.S).group(1)
        alt = re.search(r"\*\*Alt Text\*\*\n\n(.+?)(?:\n\n|$)", part, re.S).group(1)
        result.append({"head": part.splitlines()[0], "caption": caption, "hashtags": hashtags, "alt": alt})
    return result


def calendar_week_four():
    week = re.split(r"^## Woche \d$", CALENDAR.read_text(encoding="utf-8"), flags=re.M)[4]
    return re.findall(r"^\d+\. Slot \d+\. (\w+)\. Format: ([^.]+)\.", week, flags=re.M)


def test_file_exists_and_mentions_hamburg():
    assert DRAFT.exists()
    assert "Hamburg" in text()


def test_three_posts_match_week_four():
    found = posts()
    assert len(found) == 3
    expected = calendar_week_four()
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


def test_captions_name_hamburg_and_product():
    for post in posts():
        assert "Hamburg" in post["caption"], post["head"]
        assert "Keramik" in post["caption"] or "Geschirr" in post["caption"], post["head"]


def test_no_captions_or_hashtag_sets_repeat_weeks_one_or_two():
    earlier = []
    for path in [DRAFT_W1, DRAFT_W2]:
        earlier += posts(path.read_text(encoding="utf-8").split("## Prüfung der Regeln")[0])
    earlier_captions = {p["caption"] for p in earlier}
    earlier_tags = {frozenset(re.findall(r"#\S+", p["hashtags"])) for p in earlier}
    for post in posts():
        assert post["caption"] not in earlier_captions, post["head"]
        assert frozenset(re.findall(r"#\S+", post["hashtags"])) not in earlier_tags, post["head"]


def test_no_dashes_anywhere_in_drafts():
    for dash in ["-", "–", "—"]:
        assert dash not in text(), repr(dash)


def test_captions_have_no_forbidden_terms_or_invented_facts():
    for post in posts():
        lowered = post["caption"].lower()
        for term in FORBIDDEN_IN_CAPTIONS + INVENTED_IN_CAPTIONS:
            assert term not in lowered, (post["head"], term)


def test_body_has_no_shipping_or_shop_terms():
    lowered = body().lower()
    for term in ["shop", "versand", "etsy", "pinterest"]:
        assert term not in lowered, term


def test_only_allowed_prices():
    prices = set(re.findall(r"(\d+)\s*(?:EUR|€)", text()))
    assert prices <= {"350", "15", "20"}


def test_rule_check_uses_ids_only():
    check = text().split("## Prüfung der Regeln")[1]
    for rule in [
        "no_private_address", "delivery_hamburg_only", "fixed_prices",
        "no_platform_automation", "external_publish", "ad_spend", "brand_voice",
    ]:
        assert f"{rule}: ok" in check, rule


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
