# M3 und M4 Review

Ich prüfe hier die Entwürfe für m3 und m4 gegen constraints.yaml Version 2.

## Verifikation

Nr | Regel-ID | Datei und Zeile | Befehl | Status
|---|---|---|---|---|

## Prüfzeilen

Ich habe den Abschnitt neu aufgebaut.

no_private_address: ungeprüft

delivery_hamburg_only: ungeprüft

fixed_prices: ungeprüft

no_platform_automation: ungeprüft

external_publish: ungeprüft

ad_spend: ungeprüft

brand_voice: ungeprüft

m3_anzeige.md:9: ungeprüft

m4_antworten.md:47: ungeprüft

m4_bewertungsanfrage.md:52: ungeprüft

## Testlauf

Status: nicht ausgeführt (43/1 aus anderem Worktree)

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

Ergebnis des Laufs: nicht ausgeführt (43/1 aus anderem Worktree).

## Ergebnis

offen
