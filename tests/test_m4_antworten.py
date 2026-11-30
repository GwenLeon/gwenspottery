import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m4_antworten.md"

# constraints.yaml is not in the worktree, so this list stands in for it.
# "liefer" is left out on purpose: the delivery rule prescribes the phrase
# "persönlich geliefert in Hamburg".
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "nachlass", "nachläss", "sonderpreis", "reduziert", "prozent",
    "gutschein", "angebot", "adresse", "straße", "strasse", "olivgrün",
    "preis",
]

# Claims the reviewer asked to keep out of the templates.
UNBACKED_CLAIMS = [
    "brenne", "düne", "nordsee", "für jeden tag", "sieht anders aus",
]

# Any hint at another way to get the goods from outside Hamburg.
OTHER_CHANNELS = ["paket", "dhl", "hermes", "abhol", "post", "schick"]

DASHES = re.compile(r"[-–—]")
EURO = re.compile(r"(\d+)\s*(?:€|EUR)")
ALLOWED_PRICES = {"350", "15", "20"}


def text():
    return DRAFT.read_text(encoding="utf-8")


def templates():
    return re.findall(r"^## (T\d+ .*?)$\n(.*?)(?=^## |\Z)", text(), re.M | re.S)


def quotes(body):
    return " ".join(l[1:].strip() for l in body.splitlines() if l.startswith(">"))


def template(prefix):
    for head, body in templates():
        if head.startswith(prefix):
            return quotes(body)
    raise AssertionError(prefix)


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def test_at_least_eight_templates_each_marked_as_draft():
    found = templates()
    assert len(found) >= 8
    for head, body in found:
        assert "Entwurf, Gwen sendet selbst." in body, head
        assert quotes(body), head


def test_whole_file_has_no_dashes():
    assert not DASHES.search(text())


def test_no_forbidden_terms_anywhere_in_file():
    lowered = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lowered, term


def test_no_unbacked_claims_in_templates():
    for head, body in templates():
        lowered = quotes(body).lower()
        for claim in UNBACKED_CLAIMS:
            assert claim not in lowered, (head, claim)


def test_no_phone_number_or_email():
    assert "6425430" not in text()
    assert "@" not in text()


def test_only_allowed_prices_in_file():
    amounts = EURO.findall(text())
    assert amounts
    for amount in amounts:
        assert amount in ALLOWED_PRICES, amount


def test_prices_match_products():
    for head, body in templates():
        q = quotes(body)
        for m in EURO.finditer(q):
            before = q[max(0, m.start() - 40):m.start()].lower()
            if m.group(1) == "350":
                assert "set" in before, head
            elif m.group(1) == "15":
                assert "klein" in before, head
            else:
                assert "groß" in before, head


def test_outside_hamburg_is_a_polite_no_without_alternative():
    q = template("T4").lower()
    assert "leider" in q
    assert "danke" in q
    assert "nur persönlich in hamburg" in q
    for word in OTHER_CHANNELS:
        assert word not in q, word


def test_delivery_template_uses_prescribed_phrase():
    assert "persönlich geliefert in Hamburg" in template("T3")


def test_set_template_says_schilfgruen():
    assert "Schilfgrün" in template("T1")


def test_templates_use_du_and_ich():
    for head, body in templates():
        q = quotes(body)
        if head.startswith("T5"):
            continue
        assert re.search(r"\b(du|dir|dich|dein\w*)\b", q), head
        assert re.search(r"\b(ich|mir|mich)\b", q, re.I), head


def test_measurement_is_manual_and_privacy_friendly():
    body = section("Messung")
    assert "manuell" in body
    assert "Tracking Pixel" in body
    assert "Dritt" in body


def test_checks_name_rule_ids():
    body = section("Prüfungen")
    assert body.count("constraints.yaml") == 1
    for rule in [
        "no_private_address: ok",
        "delivery_hamburg_only: ok",
        "fixed_prices: ok",
        "no_platform_automation: ok",
        "external_publish: ok",
        "ad_spend: ok",
        "brand_voice: ok",
    ]:
        assert rule in body, rule
