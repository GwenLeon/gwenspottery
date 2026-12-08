"""Checks for MARKETING/drafts/weihnachten_plan.md (task xmas-plan-write)."""

import importlib.util
import os
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "MARKETING" / "drafts" / "weihnachten_plan.md"
IDEAS = ROOT / "MARKETING" / "drafts" / "weihnachten_ideen.md"
C2_SCRIPT = ROOT / "scripts" / "c2_check.py"

# Source: the forbidden list in the task brief xmas-plan-write.
# constraints.yaml is not in this worktree. test_forbidden_constraints_yaml
# checks the real patterns whenever the file is present.
FORBIDDEN_WORDS = [
    "versand", "etsy", "shop", "pinterest", "rabatt", "reduziert", "preis",
    "angebot", "gutschein", "prozent", "adresse", "straße", "olivgrün",
]
DASHES = ["-", "–", "—"]
# The open point IDs are fixed by the brief and contain a hyphen.
# They are identifiers, not punctuation, and are the only allowed exception.
OPEN_IDS = ["q-netzwerke", "q-rhythmus", "q-aktion"]
CHANNELS = {"Instagram Feed", "Instagram Story", "Google Post"}
WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
RULE_IDS = [
    "brand_voice", "fixed_prices", "delivery_hamburg_only",
    "no_private_address", "external_publish", "ad_spend",
]
AD_NOTE = (
    "Ab hier sind 9 Beiträge live, damit ist der Anzeigentest laut Brief "
    "möglich (ad_spend, braucht Gwens Freigabe)."
)
START, END, EARLIEST_GATE = date(2026, 12, 4), date(2026, 12, 31), date(2026, 12, 5)
# Ideas that belong to Advent and gift giving, and ideas for after the feast.
ADVENT_ONLY = {1, 2, 3, 6, 8, 9, 11}
AFTER_ONLY = {5, 7, 12}

ROW = re.compile(
    r"^(?P<n>\d+)\. Datum (?P<d>\d\d)\.(?P<m>\d\d)\.(?P<y>\d{4}), (?P<wd>\w+)\. "
    r"Kanal: (?P<kanal>[^.]+)\. "
    r"Format: (?P<format>.+?)\. "
    r"Idee: Idee (?P<idee>\d+)\. "
    r"Material von Gwen: (?P<material>.+?)\. "
    r"Freigabe bis: (?P<fd>\d\d)\.(?P<fm>\d\d)\.(?P<fy>\d{4})\.(?P<rest>.*)$"
)


def text():
    return PLAN.read_text(encoding="utf-8")


def section(name):
    t = text()
    start = t.index(f"## {name}\n")
    nxt = t.find("\n## ", start + 1)
    return t[start:] if nxt == -1 else t[start:nxt]


def numbered_lines():
    return [l for l in section("Plan").splitlines() if re.match(r"^\d+\. ", l)]


def rows():
    out = []
    for line in numbered_lines():
        m = ROW.match(line)
        assert m, f"Zeile passt nicht zum Muster: {line[:70]}"
        g = m.groupdict()
        g["date"] = date(int(g["y"]), int(g["m"]), int(g["d"]))
        g["gate"] = date(int(g["fy"]), int(g["fm"]), int(g["fd"]))
        g["line"] = line
        out.append(g)
    return out


def idea_numbers():
    return {int(n) for n in re.findall(r"^## Idee (\d+):", IDEAS.read_text(encoding="utf-8"), re.M)}


# (a) and (b)
def test_rows_dates_and_weekdays():
    rs = rows()
    assert len(rs) >= 20
    assert [int(r["n"]) for r in rs] == list(range(1, len(rs) + 1))
    for r in rs:
        assert START <= r["date"] <= END, r["line"][:40]
        assert r["date"] >= date(2026, 12, 7), "erster Beitrag frühestens Mo 7.12."
        assert r["wd"] == WEEKDAYS[r["date"].weekday()], r["line"][:40]
    assert [r["date"] for r in rs] == sorted(r["date"] for r in rs)


def test_rows_fields_channel_and_idea():
    known = idea_numbers()
    assert known >= set(range(1, 13))
    for r in rows():
        assert r["kanal"] in CHANNELS, r["kanal"]
        assert r["format"].strip() and r["material"].strip()
        assert int(r["idee"]) in known, r["idee"]


def test_rows_ideas_fit_season():
    for r in rows():
        idee = int(r["idee"])
        if idee in ADVENT_ONLY:
            assert r["date"] < date(2026, 12, 24), r["line"][:40]
        if idee in AFTER_ONLY:
            assert r["date"] > date(2026, 12, 25), r["line"][:40]


def test_rows_no_idea_on_three_days_in_a_row():
    rs = rows()
    for a, b, c in zip(rs, rs[1:], rs[2:]):
        assert not (a["idee"] == b["idee"] == c["idee"]), a["line"][:40]


# (c) and (d)
def test_weekly_gate_before_post_and_bundled():
    gates = defaultdict(set)
    for r in rows():
        assert r["gate"] < r["date"], r["line"][:40]
        assert r["gate"] >= EARLIEST_GATE, r["line"][:40]
        gates[r["date"].isocalendar()[:2]].add(r["gate"])
    for week, g in gates.items():
        assert len(g) == 1, week


def test_weekly_feed_limit():
    feed = Counter(r["date"].isocalendar()[:2] for r in rows() if r["kanal"] == "Instagram Feed")
    for week, n in feed.items():
        assert n <= 3, week


# (e)
def test_offene_punkte_before_plan():
    t = text()
    assert t.index("## Offene Punkte") < t.index("## Plan")
    first = re.search(r"^## .*$", t, re.M).group(0)
    assert first == "## Offene Punkte"
    off = section("Offene Punkte")
    items = [l for l in off.splitlines() if re.match(r"^\d+\. ", l)]
    assert len(items) == 3
    for qid, item in zip(OPEN_IDS, items):
        assert qid in item
        assert item.count("Bei anderer Antwort:") == 1
        assert "Gewählter Standard:" in item
    assert "Anfragetag" in off
    # The last enquiry day is Gwen's decision: no invented date in q-aktion.
    assert not re.search(r"\d+\.\d+\.", items[2][3:])


# (f)
def test_anzeige_note_at_ninth_feed_row():
    rs = rows()
    feed = [r for r in rs if r["kanal"] == "Instagram Feed"]
    assert len(feed) >= 9
    assert feed[8]["rest"].strip() == AD_NOTE
    assert text().count(AD_NOTE) == 1
    for r in rs:
        assert "anzeige" not in r["kanal"].lower()
        if r is not feed[8]:
            assert "anzeige" not in r["line"].lower(), r["line"][:40]


def test_anzeige_no_amount():
    t = text()
    assert not re.search(r"\beuro?\b", t, re.I)
    assert "€" not in t
    assert not re.search(r"\d+\s*(eur|euro|€)", t, re.I)


# (g)
def without_ids(t):
    for qid in OPEN_IDS:
        t = t.replace(qid, "")
    return t


def test_forbidden_words_and_dashes():
    t = without_ids(text())
    low = t.lower()
    for w in FORBIDDEN_WORDS:
        assert w not in low, w
    for d in DASHES:
        assert d not in t, repr(d)
    for qid in OPEN_IDS:
        assert qid in text()


def test_forbidden_constraints_yaml():
    path = Path(os.environ.get("CONSTRAINTS_YAML", ROOT / "constraints.yaml"))
    if not path.is_file():
        pytest.skip("constraints.yaml not in this worktree")
    spec = importlib.util.spec_from_file_location("c2_check", C2_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    t = without_ids(text())
    for rule_id, patterns in mod.load_rules(path):
        for p in patterns:
            assert not p.search(t), rule_id


# (h)
def test_rule_ids_in_pruefung():
    p = section("Prüfung der Regeln")
    lines = [l for l in p.splitlines()[1:] if l.strip()]
    assert lines == [f"{r}: ok" for r in RULE_IDS]
    assert text().endswith("\n")
