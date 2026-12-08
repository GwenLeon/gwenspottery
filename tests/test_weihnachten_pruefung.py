"""Checks for MARKETING/drafts/weihnachten_pruefung.md (task xmas-pruefung)."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFTS = ROOT / "MARKETING" / "drafts"
REPORT = DRAFTS / "weihnachten_pruefung.md"

FILES = [
    "weihnachten_ideen.md",
    "weihnachten_owner_liste.md",
    "weihnachten_plan.md",
    "weihnachten_texte_a.md",
    "weihnachten_texte_b.md",
]
RULE_IDS = [
    "brand_voice", "fixed_prices", "delivery_hamburg_only",
    "no_private_address", "external_publish", "ad_spend",
    "no_platform_automation",
]
# Expected outcome per (file, rule). Anything not listed must be "ok".
EXPECTED = {("weihnachten_plan.md", "brand_voice"): "FAIL"}
# Dash lines actually present in the drafts (file, line number).
KNOWN_DASH_LINES = {
    ("weihnachten_plan.md", 7),
    ("weihnachten_plan.md", 8),
    ("weihnachten_plan.md", 9),
    ("weihnachten_plan.md", 24),
}
DASHES = re.compile(r"[-–—]")
TRIGGER_WORDS = re.compile(
    r"günstig|rabatt|reduziert|versand|etsy|shop|pinterest|preis", re.IGNORECASE
)
LINE = re.compile(r"^(?P<file>\S+\.md) (?P<rule>[a-z_]+): (?P<status>ok|FAIL)(?P<rest>.*)$")


def report():
    return REPORT.read_text(encoding="utf-8")


def report_lines():
    return [m for m in (LINE.match(l) for l in report().splitlines()) if m]


def draft_lines(name):
    return (DRAFTS / name).read_text(encoding="utf-8").splitlines()


def test_one_line_per_file_and_rule():
    seen = {}
    for m in report_lines():
        key = (m["file"], m["rule"])
        assert key not in seen, key
        seen[key] = m["status"]
    assert set(seen) == {(f, r) for f in FILES for r in RULE_IDS}
    for key, status in seen.items():
        assert status == EXPECTED.get(key, "ok"), (key, status)


def test_summary_count_matches():
    fails = sum(1 for m in report_lines() if m["status"] == "FAIL")
    oks = sum(1 for m in report_lines() if m["status"] == "ok")
    assert f"35 Prüfzeilen, davon {oks} ok und {fails} FAIL" in report()


def test_report_has_no_dashes_or_trigger_words():
    t = report()
    assert "fixed_prices" in t and "brand_voice" in t
    assert not DASHES.search(t), DASHES.findall(t)
    assert not TRIGGER_WORDS.search(t), TRIGGER_WORDS.findall(t)


def test_drafts_dash_scan_matches_report():
    found = set()
    for name in FILES:
        for i, line in enumerate(draft_lines(name), 1):
            if DASHES.search(line):
                found.add((name, i))
    # Lists every dash line found, so a new one shows up in the failure.
    assert found == KNOWN_DASH_LINES, sorted(found)
    dash_files = {f for f, _ in found}
    for m in report_lines():
        if m["rule"] == "brand_voice":
            assert (m["status"] == "FAIL") == (m["file"] in dash_files), m["file"]


def test_drafts_prices_only_published():
    for name in FILES:
        text = (DRAFTS / name).read_text(encoding="utf-8")
        for amount in re.findall(r"(\d+)\s*(?:EUR|€|Euro)", text):
            assert amount in {"15", "20", "350"}, (name, amount)


def test_cited_lines_exist_and_match():
    # Each "Zeile N" or "Zeilen N, M und K" citation must point at a line that
    # carries the claim of that row.
    checks = {
        ("weihnachten_ideen.md", 3): "veröffentlicht",
        ("weihnachten_owner_liste.md", 28): "freigegeben",
        ("weihnachten_owner_liste.md", 9): "Budget",
        ("weihnachten_plan.md", 3): "veröffentlicht",
        ("weihnachten_plan.md", 24): "persönlich geliefert in Hamburg",
        ("weihnachten_plan.md", 33): "ad_spend",
        ("weihnachten_texte_a.md", 3): "postet selbst",
        ("weihnachten_texte_a.md", 19): "15 EUR",
        ("weihnachten_texte_a.md", 27): "350 EUR",
        ("weihnachten_texte_a.md", 43): "persönlich in Hamburg",
        ("weihnachten_texte_a.md", 51): "persönlich in Hamburg",
        ("weihnachten_texte_b.md", 3): "veröffentlicht",
        ("weihnachten_texte_b.md", 25): "persönlich geliefert in Hamburg",
        ("weihnachten_texte_b.md", 36): "persönlich geliefert in Hamburg",
    }
    for (name, n), needle in checks.items():
        assert needle in draft_lines(name)[n - 1], (name, n, needle)
    for name, n in KNOWN_DASH_LINES:
        assert "q-" in draft_lines(name)[n - 1], (name, n)
    # Every citation in the report is covered by the checks above.
    cited = set()
    for m in report_lines():
        for group in re.findall(r"Zeilen? ([\d, und]+)", m["rest"]):
            for n in re.findall(r"\d+", group):
                cited.add((m["file"], int(n)))
    assert cited <= set(checks) | KNOWN_DASH_LINES, sorted(cited - set(checks) - KNOWN_DASH_LINES)
