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
        if code == "S5":
            # The shot list still says "Lieferung"; the owner page uses "persönliche Übergabe".
            assert "persönliche Übergabe in Hamburg" in lines[0], lines[0]
        else:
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


def sec4():
    text = body()
    assert "## 4. Geplante Änderungen am Google Profil, nur Vorschlag" in text
    return text[text.index("## 4. "):]


def test_section_4_says_nothing_is_live():
    s = sec4()
    assert "am Google Profil, bei Instagram, bei Meta und bei Metricool nichts geändert" in s
    assert "eigene Human Gate Karte" in s


def test_section_4_product_prices_only():
    s = sec4()
    for price in ("350 EUR", "15 EUR", "20 EUR"):
        assert price in s, price
    for match in re.finditer(r"(\d[\d.,]*)\s*EUR", s):
        assert match.group(1) in ALLOWED_PRICE_NUMBERS, match.group(0)


def test_google_service_area_is_hamburg():
    s = sec4()
    lines = [l.strip() for l in s.splitlines() if l.strip().startswith("Servicegebiet:")]
    assert lines == ["Servicegebiet: Hamburg"], lines
    assert "Deutschland wird entfernt" in s


def test_opening_hours_is_open_question():
    s = sec4()
    assert "Öffnungszeiten" in s
    assert "offene Frage" in s
    assert re.search(r"\d{1,2}[:.]\d{2}", s) is None


def test_section_4_names_each_rule_id():
    s = sec4()
    for rule in (
        "no_private_address",
        "delivery_hamburg_only",
        "fixed_prices",
        "no_platform_automation",
        "external_publish",
        "ad_spend",
        "brand_voice",
    ):
        assert f"{rule}: ok." in s, rule


def test_section_4_dishwasher_claim_only_for_set():
    s = sec4()
    assert "Das Set ist spülmaschinengeeignet und mikrowellengeeignet." in s
    assert "Das Geschirr ist spülmaschinengeeignet" not in s


def test_no_discount_words_even_in_denial():
    lower = body().lower()
    for word in ("Nachlass", "Nachlässe", "Rabatt", "ermäßigt", "Gutschein", "Aktion", "Angebot"):
        assert word.lower() not in lower, word


def test_runner_handoff_for_tests_present():
    s = sec4()
    assert "Runner Handoff" in s
    assert "tests/test_start_here.py" in s
    # The command itself lives in the handoff notes, not in the owner page.
    assert "pytest" not in body()


def test_no_leftover_process_notes_or_shipping_noun():
    text = body()
    assert "Prüfung in dieser Sitzung" not in text
    assert "Lieferung" not in text
    assert "constraints.yaml" not in text


def test_open_point_dishwasher_claim_recorded():
    s = sec4()
    assert "### 4.8 Offene Punkte" in s
    open_points = s[s.index("### 4.8 Offene Punkte"):]
    assert "google_beschreibung.md" in open_points
    assert "Zeile 5" in open_points
    assert "spülmaschinengeeignet und mikrowellengeeignet" in open_points
