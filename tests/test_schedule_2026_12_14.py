import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEDULE = ROOT / "MARKETING" / "schedule" / "2026-12-14.json"
SHOT_LIST = ROOT / "MARKETING" / "drafts" / "m2_shot_list.md"

PLACEHOLDER = "Foto folgt von Gwen"
SOCIAL_PREFIX = "Bilder/social/"
# The becher post uses the existing website photo, not a dated social crop
BECHER_PHOTO = "Bilder/keramik-becher-schilfgruen.jpeg"
DATED_SOCIAL_PREFIX = "Bilder/social/2026-12-14-"
# Photos Gwen still has to deliver, per post id. Each path must also be named
# in that post's needs_from_gwen and in the shot list Nachtrag.
PLANNED_SOCIAL = {
    "reelmontag": ["Bilder/social/montag_14_12_reel.jpg"],
    "storydienstag": ["Bilder/social/dienstag_15_12_story.jpg"],
    "karussellsamstag": [
        "Bilder/social/samstag_19_12_karussell_1.jpg",
        "Bilder/social/samstag_19_12_karussell_2.jpg",
        "Bilder/social/samstag_19_12_karussell_3.jpg",
    ],
}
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
DISCOUNT_WORDS = ["nachl", "rabatt"]
# Format from the brief: one file per week, every post with id, at (time with zone), kind, caption, media
REQUIRED_KEYS = {"id", "at", "kind", "caption", "hashtags", "alt_text", "media", "needs_from_gwen"}
ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]{0,39}$")
ALLOWED_KINDS = {"image", "carousel", "reel", "story"}
FEED_KINDS = {"image", "carousel", "reel"}
# Fields that are not copy: file paths, ISO timestamps and the week date contain hyphens by design
NON_COPY_KEYS = {"media", "at", "week"}


def schedule():
    return json.loads(SCHEDULE.read_text(encoding="utf-8"))


def posts():
    return schedule()["posts"]


def shot_text():
    return SHOT_LIST.read_text(encoding="utf-8")


def nachtrag():
    match = re.search(r"^## Nachtrag Woche 14\.12\.\n(.*?)(?=^## |\Z)", shot_text(), flags=re.M | re.S)
    assert match, "shot list has no 'Nachtrag Woche 14.12.' section"
    return match.group(1)


def day_of(post):
    return post["at"][:10]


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


def test_brief_format():
    data = schedule()
    assert data["week"] == "2026-12-14"
    ids = [post["id"] for post in data["posts"]]
    assert len(ids) == len(set(ids)), "post ids must be unique"
    for post in data["posts"]:
        assert REQUIRED_KEYS <= set(post), post.get("id")
        assert ID_PATTERN.match(post["id"]), post["id"]
        assert post["kind"] in ALLOWED_KINDS, post["kind"]
        # A time with zone: ISO 8601 with a UTC offset, Berlin winter time here
        stamp = datetime.fromisoformat(post["at"])
        assert stamp.tzinfo is not None, post["at"]
        assert post["at"].endswith("+01:00"), post["at"]
        assert isinstance(post["caption"], str) and post["caption"].strip(), post["id"]
        assert isinstance(post["media"], list) and post["media"], post["id"]
        assert all(path.startswith("Bilder/") for path in post["media"]), post["id"]


def test_loads_json():
    data = schedule()
    assert data["status"] == "entwurf"
    for post in data["posts"]:
        assert 5 <= len(post["hashtags"]) <= 8, post["id"]
        assert all(tag.startswith("#") for tag in post["hashtags"]), post["id"]
    # The 16.12 feed text and the story overlay are suggestions for Gwen to decide on
    by_day = {day_of(post): post for post in data["posts"]}
    assert by_day["2026-12-16"]["markierung"] == "Vorschlag"
    for post in data["posts"]:
        if post["kind"] == "story":
            assert post["overlay"]["markierung"] == "Vorschlag", post["id"]
    # The last enquiry date stays open until Gwen sets it
    assert any("[DATUM]" in text for post in data["posts"] for text in copy_strings(post["caption"]))
    assert any("[DATUM]" in item for post in data["posts"] for item in post["needs_from_gwen"])


def test_post_counts():
    kinds = [post["kind"] for post in schedule()["posts"]]
    assert len(kinds) == 4
    assert sum(kind in FEED_KINDS for kind in kinds) == 3
    assert kinds.count("story") == 1


def test_owner_approved_false():
    data = schedule()
    assert data["owner_approved"] is False


def test_planned_social_listed_in_needs_from_gwen():
    # Gwen's own photos are still planned, so each one must be asked for in that post's needs_from_gwen
    by_id = {post["id"]: post for post in posts()}
    assert set(PLANNED_SOCIAL) <= set(by_id)
    for post_id, paths in PLANNED_SOCIAL.items():
        for path in paths:
            assert f"{PLACEHOLDER}: {path}" in by_id[post_id]["needs_from_gwen"], (post_id, path)


def test_images_point_to_released_photos():
    # Every post shows an existing website photo, never a planned social crop, the WhatsApp photos or the logo
    for post in posts():
        for image in post["media"]:
            assert IMAGE_PATTERN.match(image), (post["id"], image)
            assert (ROOT / image).is_file(), (post["id"], image)
            assert not image.startswith(SOCIAL_PREFIX), (post["id"], image)


def test_media_exists_or_listed_in_needs_from_gwen():
    for post in posts():
        for image in post["media"]:
            if (ROOT / image).is_file():
                # A delivered photo is fine if it is a website photo or a planned social photo
                assert IMAGE_PATTERN.match(image) or image in PLANNED_SOCIAL.get(post["id"], []), image
            else:
                assert f"{PLACEHOLDER}: {image}" in post["needs_from_gwen"], (post["id"], image)


def test_shot_list_nachtrag_names_social_paths():
    lines = nachtrag().splitlines()
    paths = {path for planned in PLANNED_SOCIAL.values() for path in planned}
    assert paths, "PLANNED_SOCIAL has no paths"
    for path in sorted(paths):
        assert any(line.strip() == f"{PLACEHOLDER}: {path}" for line in lines), path


def test_shot_list_no_discount_word():
    lowered = shot_text().lower()
    for word in DISCOUNT_WORDS:
        assert word not in lowered, word


def test_no_dashes():
    for post in posts():
        for text in copy_strings(post):
            for dash in DASHES:
                assert dash not in text, (post["id"], dash, text)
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


def test_becher_uses_source_photo():
    # The 16.12 becher post keeps the existing website photo, no 2026-12-14 social crop is made
    by_id = {post["id"]: post for post in posts()}
    becher = by_id["bechermittwoch"]
    assert becher["media"] == [BECHER_PHOTO]
    assert (ROOT / BECHER_PHOTO).is_file(), BECHER_PHOTO
    for post in posts():
        for image in post["media"]:
            assert not image.startswith(DATED_SOCIAL_PREFIX), (post["id"], image)
    # The crop note tells Gwen the 4:5 frame and the 1080 px width at upload
    crop_notes = [item for item in becher["needs_from_gwen"] if "4:5" in item and "1080" in item]
    assert crop_notes, becher["needs_from_gwen"]
