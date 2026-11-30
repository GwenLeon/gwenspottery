"""Tests für MARKETING/report/weekly_report.py. Nur Standardbibliothek."""
import ast
import importlib.util
import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKRIPT = ROOT / "MARKETING" / "report" / "weekly_report.py"
FIXTURE = ROOT / "tests" / "fixtures" / "weekly_metrics.csv"

ERLAUBTE_IMPORTE = {"csv", "sys", "pathlib", "argparse", "datetime", "math", "statistics"}
STRICHE = ["-", "‐", "‑", "‒", "–", "—", "―", "−"]
KOPF = "week_start,reach,profile_visits,followers,dms,enquiries,ad_cost_eur\n"


def lade_skript():
    spec = importlib.util.spec_from_file_location("weekly_report", SKRIPT)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def bericht_aus(csv_text, dateiname="metriken.csv"):
    """Schreibt die CSV, erzeugt den Bericht über main() und gibt den Text zurück."""
    modul = lade_skript()
    with tempfile.TemporaryDirectory() as ordner:
        eingabe = Path(ordner) / dateiname
        ausgabe = Path(ordner) / "bericht.md"
        eingabe.write_text(csv_text, encoding="utf-8")
        code = modul.main([str(eingabe), str(ausgabe)])
        assert code == 0
        return ausgabe.read_text(encoding="utf-8")


def fehler_aus(csv_text):
    """Gibt die Fehlermeldung von lies_wochen zurück."""
    modul = lade_skript()
    with tempfile.TemporaryDirectory() as ordner:
        eingabe = Path(ordner) / "metriken.csv"
        eingabe.write_text(csv_text, encoding="utf-8")
        try:
            modul.lies_wochen(eingabe)
        except modul.CsvFehler as fehler:
            return str(fehler)
    raise AssertionError("Es kam kein Fehler, die Datei wurde gelesen.")


def abschnitt_drei_aenderungen(text):
    zeilen = text.splitlines()
    start = zeilen.index("## Drei Änderungen für nächste Woche")
    rest = zeilen[start + 1:]
    ende = next((i for i, zeile in enumerate(rest) if zeile.startswith("## ")), len(rest))
    return rest[:ende]


def test_cost_per_enquiry_fixture_week():
    modul = lade_skript()
    wochen = modul.lies_wochen(FIXTURE)
    neu = wochen[-1]
    assert neu["enquiries"] == 3
    assert modul.kosten_pro_anfrage(neu) == "2,60 EUR"
    text = bericht_aus(FIXTURE.read_text(encoding="utf-8"))
    assert "Werbekosten geteilt durch Anfragen: 2,60 EUR." in text


def test_report_has_exactly_three_numbered_changes():
    text = bericht_aus(FIXTURE.read_text(encoding="utf-8"))
    nummeriert = [zeile for zeile in abschnitt_drei_aenderungen(text) if re.match(r"^\d+\. ", zeile)]
    assert [zeile.split(" ", 1)[0] for zeile in nummeriert] == ["1.", "2.", "3."]


def test_zero_enquiries_shows_keine_anfragen():
    csv_text = KOPF + "2026-11-02,980,64,412,7,2,6.00\n2026-11-09,1150,58,419,5,0,7.80\n"
    text = bericht_aus(csv_text)
    assert "Werbekosten geteilt durch Anfragen: keine Anfragen." in text
    modul = lade_skript()
    assert modul.kosten_pro_anfrage({"enquiries": 0, "ad_cost_eur": 7.8}) == "keine Anfragen"


def test_blank_cell_gives_german_error():
    csv_text = KOPF + "2026-11-02,980,64,412,7,2,6.00\n2026-11-09,,58,419,5,3,7.80\n"
    assert fehler_aus(csv_text) == "Zeile 3, Spalte reach: Der Wert fehlt. Bitte eine Zahl eintragen."


def test_text_cell_gives_german_error():
    csv_text = KOPF + "2026-11-02,980,64,412,7,2,6.00\n2026-11-09,1150,58,419,abc,3,7.80\n"
    assert fehler_aus(csv_text) == "Zeile 3, Spalte dms: 'abc' ist keine Zahl."


def test_fractional_count_gives_german_error():
    csv_text = KOPF + "2026-11-02,980,64,412,7,2,6.00\n2026-11-09,1150.5,58,419,5,3,7.80\n"
    assert fehler_aus(csv_text) == "Zeile 3, Spalte reach: '1150.5' ist keine ganze Zahl."


def test_float_cell_is_accepted():
    csv_text = KOPF + "2026-11-02,980.0,64,412,7,2,6.00\n2026-11-09,1150.0,58,419,5,3,7.80\n"
    modul = lade_skript()
    with tempfile.TemporaryDirectory() as ordner:
        eingabe = Path(ordner) / "metriken.csv"
        eingabe.write_text(csv_text, encoding="utf-8")
        wochen = modul.lies_wochen(eingabe)
    assert wochen[-1]["reach"] == 1150
    assert isinstance(wochen[-1]["reach"], int)


def test_missing_column_gives_german_error():
    csv_text = "week_start,reach\n2026-11-02,980\n2026-11-09,1150\n"
    assert fehler_aus(csv_text) == (
        "Diese Spalten fehlen in der Datei: profile_visits, followers, dms, enquiries, ad_cost_eur."
    )


def test_report_is_german_and_has_no_dashes():
    text = bericht_aus(FIXTURE.read_text(encoding="utf-8"))
    assert text.startswith("# Wochenbericht")
    assert "Drei Änderungen für nächste Woche" in text
    for strich in STRICHE:
        assert strich not in text, f"Strich im Bericht gefunden: {strich!r}"


def test_zero_enquiries_report_has_no_dashes():
    csv_text = KOPF + "2026-11-02,980,64,412,7,2,6.00\n2026-11-09,1150,58,419,5,0,7.80\n"
    text = bericht_aus(csv_text)
    for strich in STRICHE:
        assert strich not in text, f"Strich im Bericht gefunden: {strich!r}"


def test_dash_in_file_name_is_not_printed_in_report():
    text = bericht_aus(FIXTURE.read_text(encoding="utf-8"), dateiname="metriken-2026.csv")
    assert "Datei metriken 2026.csv" in text
    for strich in STRICHE:
        assert strich not in text, f"Strich im Bericht gefunden: {strich!r}"


def test_source_line_names_file_and_period():
    text = bericht_aus(FIXTURE.read_text(encoding="utf-8"))
    assert "Export aus Metricool oder Meta, Datei metriken.csv." in text
    assert "Woche ab 09.11.2026 bis 15.11.2026" in text
    assert "verglichen mit der Vorwoche ab 02.11.2026" in text


def test_missing_file_gives_german_error():
    modul = lade_skript()
    try:
        modul.lies_wochen(Path(tempfile.gettempdir()) / "gibt_es_nicht_weekly_report.csv")
    except modul.CsvFehler as fehler:
        assert "kann nicht gelesen werden" in str(fehler)
        return
    raise AssertionError("Es kam kein Fehler für eine fehlende Datei.")


def test_only_allowed_imports():
    baum = ast.parse(SKRIPT.read_text(encoding="utf-8"))
    importe = set()
    for knoten in ast.walk(baum):
        if isinstance(knoten, ast.Import):
            for alias in knoten.names:
                importe.add(alias.name.split(".")[0])
        elif isinstance(knoten, ast.ImportFrom):
            importe.add((knoten.module or "").split(".")[0])
    assert importe <= ERLAUBTE_IMPORTE, f"Nicht erlaubte Importe: {importe - ERLAUBTE_IMPORTE}"
