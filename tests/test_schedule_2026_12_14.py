import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEDULE = ROOT / "MARKETING" / "schedule" / "2026-12-14.json"
SHOT_LIST = ROOT / "MARKETING" / "drafts" / "m2_shot_list.md"

PLACEHOLDER = "Foto folgt von Gwen"
# Only existing website photos. Never the WhatsApp photos or the logo.
IMAGE_PATTERN = re.compile(r"^Bilder/(keramik-[a-z0-9-]+\.jpeg|hero_keramik\.jpg)$")
ALLOWED_PRICES = {"350", "15", "20"}
PRICE_PATTERN = re.compile(r"(\d+)\s*(EUR|€|Euro)")
DASHES = ["-", "–", "—"]
FORBIDDEN_TERMS = [
    "adresse", "straße", "strasse", "hausnummer",
    "versand", "versende", "verschick",
    "shop", "etsy", "pinterest",
]
WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
REQUIRED_KEYS = {"date", "time", "format", "caption", "hashtags", "alt_text", "images", "needs_from_gwen"}
# Fields that are not copy: file paths and ISO dates contain hyphens by design
NON_COPY_KEYS = {"images", "date", "week_start"}


def schedule():
    return json.loads(SCHEDULE.read_text(encoding="utf-8"))


def posts():
    return schedule()["posts"]


def shot_text():
    return SHOT_LIST.read_text(encoding="utf-8")


def nachtrag():
    match = re.search(r"^## Nachtrag 14\.12\.\n(.*?)(?=^## |\Z)", shot_text(), flags=re.M | re.S)
    assert match, "shot list has no 'Nachtrag 14.12.' section"
    return match.group(1)


def copy_strings(value, skip_keys=NON_COPY_KEYS):
    """Yield every text value of a post, skipping file paths and dates."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from copy_strings(item, skip_keys)
    elif isinstance(value, dict):
        for key, item in value.items():
            if key not in skip_keys:
                yield from copy_strings(item, skip_keys)


def test_loads_json():
    data = schedule()
    assert data["week_start"] == "2026-12-14"
    assert data["status"] == "entwurf"
    assert len(data["posts"]) == 5
    kinds = [post["kind"] for post in data["posts"]]
    assert kinds.count("feed") == 3
    assert kinds.count("story") == 2
    for post in data["posts"]:
        assert REQUIRED_KEYS <= set(post), post.get("date")
        assert post["time"].endswith("+01:00"), post["time"]
        assert 5 <= len(post["hashtags"]) <= 8, post["date"]
        assert all(tag.startswith("#") for tag in post["hashtags"]), post["date"]
    # The 16.12 feed text and the story overlays are suggestions for Gwen to decide on
    by_date = {post["date"]: post for post in data["posts"]}
    assert by_date["2026-12-16"]["markierung"] == "Vorschlag"
    for post in data["posts"]:
        if post["kind"] == "story":
            assert post["overlay"]["markierung"] == "Vorschlag", post["date"]
    # The last enquiry date stays open until Gwen sets it
    assert any("[DATUM]" in text for post in data["posts"] for text in copy_strings(post["caption"]))
    assert any("[DATUM]" in item for post in data["posts"] for item in post["needs_from_gwen"])


def test_media_paths_exist():
    lines = nachtrag().splitlines()
    for post in posts():
        for image in post["images"]:
            if image == PLACEHOLDER:
                day = datetime.date.fromisoformat(post["date"])
                weekday = WEEKDAYS[day.weekday()]
                label = f"{weekday}, {day.day:02d}.{day.month:02d}."
                matches = [line for line in lines if label in line and post["format"] in line]
                assert matches, f"no Nachtrag line for {label} {post['format']}"
                continue
            assert IMAGE_PATTERN.match(image), image
            assert (ROOT / image).is_file(), image


def test_no_dashes():
    for post in posts():
        for text in copy_strings(post):
            for dash in DASHES:
                assert dash not in text, (post["date"], dash, text)
    for dash in DASHES:
        assert dash not in nachtrag(), repr(dash)


def test_only_fixed_prices():
    texts = [text for post in posts() for text in copy_strings(post)]
    texts.append(nachtrag())
    for text in texts:
        for amount, _unit in PRICE_PATTERN.findall(text):
            assert amount in ALLOWED_PRICES, amount


def test_no_forbidden_terms():
    texts = [text for post in posts() for text in copy_strings(post)]
    texts.append(nachtrag())
    for text in texts:
        lowered = text.lower()
        for term in FORBIDDEN_TERMS:
            assert term not in lowered, (term, text)


def test_owner_approved_false():
    data = schedule()
    assert data["owner_approved"] is False
