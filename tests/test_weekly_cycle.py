import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CYCLE = ROOT / "MARKETING" / "WEEKLY_CYCLE.md"
TEMPLATE = ROOT / "MARKETING" / "drafts" / "owner_setup" / "approval_batch_template.md"

# Provenance: this list is an identical copy of FORBIDDEN_TERMS in tests/test_m2_calendar.py (lines 7-11).
# constraints.yaml is not in the worktree, so this copy is a placeholder until it can be checked.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "liefer", "preis",
]
# Shipping vocabulary the owner also asked to keep out of these files.
EXTRA_TERMS = ["zustell", "geliefert", "ship"]

WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
DASHES = re.compile(r"[\-‐‑‒–—―−]")
TABLE_SEPARATOR = re.compile(r"^\|[\s:|\-]+\|$")


def cycle():
    return CYCLE.read_text(encoding="utf-8")


def template():
    return TEMPLATE.read_text(encoding="utf-8")


def table_rows():
    rows = []
    for line in cycle().splitlines():
        if not line.startswith("|") or TABLE_SEPARATOR.match(line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and cells[0] in WEEKDAYS:
            rows.append(cells)
    return rows


def test_one_step_per_weekday_with_owner_and_output():
    rows = table_rows()
    assert [r[0] for r in rows] == WEEKDAYS
    for tag, step, owner, output in rows:
        assert step, tag
        assert owner, tag
        assert "MARKETING/" in output, tag


def test_freigabefenster_end_and_queue_day_are_explicit():
    text = cycle()
    assert "schließt am Sonntag um 20:00 Uhr" in text
    assert "wird am Montag gefüllt, nicht am Mittwoch" in text
    assert "bis Montag 12:00 Uhr" in text


def test_no_reminder_without_named_mechanism():
    text = cycle()
    assert "erinnere Gwen" not in text
    assert "Gwen setzt sich selbst" in text
    assert "Der Agent legt sie nicht an" in text


def test_report_defines_measures_and_source():
    text = cycle()
    assert "Veröffentlichte Beiträge" in text
    assert "Entscheidungen je Status" in text
    assert "Instagram Insights in Meta Business Suite" in text


def test_template_has_five_fields_per_post():
    posts = re.split(r"^## Beitrag \d von 3", template(), flags=re.M)[1:]
    assert len(posts) == 3
    for post in posts:
        for field in ["Text:", "Hashtags:", "Alt Text:", "Termin:", "Entscheidung:"]:
            assert field in post, field


RULE_IDS = [
    "no_private_address", "delivery_hamburg_only", "fixed_prices", "no_platform_automation",
    "external_publish", "ad_spend", "brand_voice",
]


def test_rule_lines_are_unverified_not_ok():
    for rule in RULE_IDS:
        matches = [l for l in template().splitlines() if l.startswith(f"* {rule}: ")]
        assert len(matches) == 1, rule
        assert "unverified" in matches[0], matches[0]
        assert f"{rule}: ok" not in template(), rule


def test_template_cites_forbidden_term_source():
    assert "tests/test_m2_calendar.py" in template()


def test_waiting_state_is_centred_on_gwen():
    assert "wartet auf Freigabe von Gwen" in cycle()
    assert "Nichts wird veröffentlicht" in cycle()
    assert "Der Zustand wartet auf Freigabe von Gwen" in cycle()
    assert "Nichts wird veröffentlicht, bevor du bei einem Beitrag A angekreuzt hast" in template()


def test_template_shows_the_fields_gwen_sees_in_waiting_state():
    text = template()
    assert "Status: wartet auf Freigabe von Gwen" in text
    assert "Freigabefenster: Mittwoch bis Sonntag 20:00 Uhr" in text


def test_open_post_stays_in_queue_after_window_closes():
    text = cycle()
    assert "bleibt in der Warteschlange mit dem Status offen" in text
    assert "Er wird nicht eingeplant und nicht veröffentlicht" in text
    assert "bleibt in der Warteschlange, wird nicht eingeplant und nicht veröffentlicht" in text


def test_testlauf_note_is_present():
    assert "tests/test_weekly_cycle.py nicht ausgeführt (im Worktree nicht erlaubt)" in cycle()


def test_no_dashes_as_punctuation():
    for path in [CYCLE, TEMPLATE]:
        for line in path.read_text(encoding="utf-8").splitlines():
            if TABLE_SEPARATOR.match(line):
                continue
            assert not DASHES.search(line), f"{path.name}: {line}"


def test_no_forbidden_or_shipping_terms():
    for path in [CYCLE, TEMPLATE]:
        low = path.read_text(encoding="utf-8").lower()
        for term in FORBIDDEN_TERMS + EXTRA_TERMS:
            assert term not in low, f"{path.name}: {term}"
