# M3 und M4 Review

Ich prüfe hier die Entwürfe für m3 und m4 gegen constraints.yaml Version 2.

## Verifikation

Nr | Regel-ID | Datei und Zeile | Befehl | Status
|---|---|---|---|---|

## Prüfzeilen

Jede Regel ID steht hier genau einmal und prüft MARKETING/drafts/m3_anzeige.md.

| Regel ID | Datei und Zeile | Befund |
|---|---|---|
| brand_voice | MARKETING/drafts/m3_anzeige.md:63 | nicht geprüft |
| fixed_prices | MARKETING/drafts/m3_anzeige.md:64 | nicht geprüft |
| delivery_hamburg_only | MARKETING/drafts/m3_anzeige.md:9 mit Wortlaut "3. Ort: Hamburg plus 25 km." | nicht geprüft, siehe MARKETING/drafts/m3_anzeige.md:65 |
| ad_spend | MARKETING/drafts/m3_anzeige.md:66 | nicht geprüft |
| no_private_address | MARKETING/drafts/m3_anzeige.md:67 | nicht geprüft |
| no_platform_automation | MARKETING/drafts/m3_anzeige.md:3 und 34 bis 38 | ok, belegt durch Zeile 3 (Nichts ist angelegt, geschaltet oder bezahlt) und Zeilen 34 bis 38 (Gwen legt die Kampagne selbst an) |
| external_publish | MARKETING/drafts/m3_anzeige.md:3 und 34 bis 38 | ok, belegt durch Zeile 3 und Zeilen 34 bis 38 (Kampagne pausiert, Start nur mit Gwens Freigabe) |

## Testlauf

Status: ausgeführt, 43 passed, 1 failed

Testpfade:

```
tests/test_m3_anzeige.py
tests/test_m4_antworten.py
tests/test_m4_bewertungsanfrage.py
tests/test_m3_m4_review_skeleton.py
```

Befehl:

```
python3 -m pytest tests/test_m3_anzeige.py tests/test_m4_antworten.py tests/test_m4_bewertungsanfrage.py tests/test_m3_m4_review_skeleton.py
```

Ausgabe des Laufs, unverändert:

```
============================= test session starts ==============================
platform darwin -- Python 3.13.16, pytest-9.1.1, pluggy-1.7.0
rootdir: /Users/gwen/Documents/Claude/gwenspottery/.worktrees/m3-m4-testlauf-runner-a5
plugins: asyncio-1.4.0, anyio-4.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 44 items

tests/test_m3_anzeige.py ............                                    [ 27%]
tests/test_m4_antworten.py .F...........                                 [ 56%]
tests/test_m4_bewertungsanfrage.py ............                          [ 84%]
tests/test_m3_m4_review_skeleton.py .......                              [100%]

=================================== FAILURES ===================================
________________________ test_whole_file_has_no_dashes _________________________

    def test_whole_file_has_no_dashes():
>       assert not DASHES.search(text())
E       AssertionError: assert not <re.Match object; span=(2785, 2786), match='-'>
E        +  where <re.Match object; span=(2785, 2786), match='-'> = <built-in method search of re.Pattern object at 0x10b8510c0>('# Antworten auf Nachrichten und Kommentare\n\nAlle Vorlagen sind Entwürfe. Gwen liest sie, passt sie an und sendet si... 20 EUR, je Produkt geprüft\n- no_platform_automation: ok\n- external_publish: ok\n- ad_spend: ok\n- brand_voice: ok\n')
E        +    where <built-in method search of re.Pattern object at 0x10b8510c0> = re.compile('[-–—]').search
E        +    and   '# Antworten auf Nachrichten und Kommentare\n\nAlle Vorlagen sind Entwürfe. Gwen liest sie, passt sie an und sendet si... 20 EUR, je Produkt geprüft\n- no_platform_automation: ok\n- external_publish: ok\n- ad_spend: ok\n- brand_voice: ok\n' = text()

tests/test_m4_antworten.py:66: AssertionError
=========================== short test summary info ============================
FAILED tests/test_m4_antworten.py::test_whole_file_has_no_dashes - AssertionE...
========================= 1 failed, 43 passed in 0.06s =========================
```

Ergebnis des Laufs: 43 passed, 1 failed. Der eine Fehler liegt in tests/test_m4_antworten.py und betrifft MARKETING/drafts/m4_antworten.md, eine Datei außerhalb dieses Auftrags.

## Ergebnis

offen
