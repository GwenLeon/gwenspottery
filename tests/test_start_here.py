"""Checks for MARKETING/drafts/owner_setup/START_HERE.md."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER_SETUP = ROOT / "MARKETING" / "drafts" / "owner_setup"
DOC = OWNER_SETUP / "START_HERE.md"
SHOT_LIST = ROOT / "MARKETING" / "drafts" / "m2_shot_list.md"

ALLOWED_PRICE_NUMBERS = {"350", "15", "20"}
OWNER_SETUP_FILES = {
    "01_accounts_google.md",
    "02_meta.md",
    "02_meta_spec.md",
    "03_material.md",
    "approval_batch_template.md",
}
DRAFTS = [
    "google_beschreibung.md",
    "google_produkte.md",
    "google_posts.md",
    "instagram_bio.md",
    "faq.md",
    "m2_captions_w1.md",
    "m2_captions_w2.md",
    "m2_captions_w3.md",
    "m2_captions_w4.md",
    "m2_calendar.md",
    "m2_queue_plan.md",
    "m3_anzeige.md",
    "m4_antworten.md",
    "m4_bewertungsanfrage.md",
]
OTHER_CITIES = [
    "Berlin", "München", "Muenchen", "Köln", "Koeln", "Bremen", "Kiel",
    "Lübeck", "Frankfurt", "Stuttgart", "Leipzig", "Dresden", "Hannover",
    "Nürnberg",
]
FORBIDDEN_TERMS = [
    "Rabatt", "ermäßigt", "Versand", "Etsy", "Shop", "Pinterest",
    "Gutschein", "Angebot", "Aktion", "kostenlos", "Passwort", "password",
    "Straße", "Strasse", "Adresse", "Anschrift",
]


def body():
    return DOC.read_text(encoding="utf-8")


def section(text, start, end):
    s = text.index(start)
    e = text.index(end, s + len(start))
    return text[s:e]


def test_file_exists():
    assert DOC.is_file()


def test_steps_have_time_and_existing_owner_setup_file():
    text = body()
    sec = section(text, "## 1.", "## 2.")
    steps = re.findall(r"^\d+\. .*$", sec, re.M)
    assert len(steps) >= 8
    referenced = set()
    for step in steps:
        assert re.search(r"Zeit: ca\. \d+ Minuten", step), step
        paths = re.findall(r"MARKETING/drafts/owner_setup/(\w+\.md)", step)
        assert len(paths) == 1, step
        assert (OWNER_SETUP / paths[0]).is_file(), paths[0]
        referenced.add(paths[0])
    assert OWNER_SETUP_FILES <= referenced


def test_draft_paths_exist_and_are_named():
    text = body()
    for name in DRAFTS:
        assert f"MARKETING/drafts/{name}" in text, name
        assert (ROOT / "MARKETING" / "drafts" / name).is_file(), name


def test_every_shot_has_status():
    text = body()
    shot_names = re.findall(r"^## (S\d) (.+)$", SHOT_LIST.read_text(encoding="utf-8"), re.M)
    assert len(shot_names) == 7
    for code, name in shot_names:
        lines = [l for l in text.splitlines() if l.startswith(f"{code} ") or l.startswith(f"{code}:")]
        assert lines, code
        assert name.strip() in text, name
        assert any(
            word in lines[0] for word in ("geliefert", "offen", "nicht bekannt")
        ), lines[0]


def test_no_password_request():
    lower = body().lower()
    assert "passwort" not in lower
    assert "password" not in lower


def test_hamburg_is_named():
    assert "Hamburg" in body()


def test_no_other_city_named():
    text = body()
    for city in OTHER_CITIES:
        assert city not in text, city


def test_only_allowed_prices():
    text = body()
    assert "€" not in text
    for match in re.finditer(r"(\d[\d.,]*)\s*EUR", text):
        assert match.group(1) in ALLOWED_PRICE_NUMBERS, match.group(0)


def test_no_dashes_as_punctuation():
    text = body()
    for dash in ("-", "–", "—"):
        assert dash not in text, repr(dash)


def test_no_forbidden_terms():
    lower = body().lower()
    for term in FORBIDDEN_TERMS:
        assert term.lower() not in lower, term
