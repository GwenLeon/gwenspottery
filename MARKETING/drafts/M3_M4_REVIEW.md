# M3 und M4 Review

Ich prüfe hier die Entwürfe für m3 und m4 gegen constraints.yaml Version 2.

## Verifikation

| Regel ID | Datei und Zeile | Befehl | Status |
|---|---|---|---|
| no_private_address | m3_anzeige.md:67 | nicht ausgeführt | nicht geprüft |
| delivery_hamburg_only | m3_anzeige.md:65 | nicht ausgeführt | nicht geprüft, so steht es in m3_anzeige.md:65 |
| fixed_prices | m3_anzeige.md:64 | nicht ausgeführt | nicht geprüft |
| no_platform_automation | m3_anzeige.md:61 | nicht ausgeführt | nicht geprüft |
| external_publish | m3_anzeige.md:61 | nicht ausgeführt | nicht geprüft |
| ad_spend | m3_anzeige.md:66 | nicht ausgeführt | nicht geprüft |
| brand_voice | m3_anzeige.md:63 | nicht ausgeführt | nicht geprüft |

m3_anzeige.md:9: Befund. Die Zeile lautet "3. Ort: Hamburg plus 25 km." Das Ziel der Anzeige reicht damit 25 km über Hamburg hinaus. m3_anzeige.md:24 sagt dazu "Persönlich geliefert in Hamburg." Gwen sollte entscheiden, ob der Umkreis so bleibt. Ein Status für delivery_hamburg_only folgt daraus nicht, die Regel bleibt nach m3_anzeige.md:65 nicht geprüft.

Die Zeilen für no_platform_automation und external_publish stehen auf nicht geprüft, weil m3_anzeige.md:61 sagt: "Deshalb ist keine Regel als ok markiert."

## Prüfzeilen

Ich habe diesen Abschnitt nach der Neufassung des Auftrags (Entscheidung 170) neu aufgebaut. Jede Prüfung nenne ich nur über ihre Regel ID. Für jede der drei Dateien steht jede der sieben Regeln in einer eigenen Zeile, das sind 21 Zeilen.

no_private_address: m3_anzeige.md, ungeprüft

delivery_hamburg_only: m3_anzeige.md, ungeprüft

fixed_prices: m3_anzeige.md, ungeprüft

no_platform_automation: m3_anzeige.md, ungeprüft

external_publish: m3_anzeige.md, ungeprüft

ad_spend: m3_anzeige.md, ungeprüft

brand_voice: m3_anzeige.md, ungeprüft

no_private_address: m4_antworten.md, ungeprüft

delivery_hamburg_only: m4_antworten.md, ungeprüft

fixed_prices: m4_antworten.md, ungeprüft

no_platform_automation: m4_antworten.md, ungeprüft

external_publish: m4_antworten.md, ungeprüft

ad_spend: m4_antworten.md, ungeprüft

brand_voice: m4_antworten.md, ungeprüft

no_private_address: m4_bewertungsanfrage.md, ungeprüft

delivery_hamburg_only: m4_bewertungsanfrage.md, ungeprüft

fixed_prices: m4_bewertungsanfrage.md, ungeprüft

no_platform_automation: m4_bewertungsanfrage.md, ungeprüft

external_publish: m4_bewertungsanfrage.md, ungeprüft

ad_spend: m4_bewertungsanfrage.md, ungeprüft

brand_voice: m4_bewertungsanfrage.md, ungeprüft

Drei Stellen sehe ich mir einzeln an.

m3_anzeige.md:9: ungeprüft, einzeln zu lesen

m4_antworten.md:47: fixed_prices Befund, ungeprüft

m4_bewertungsanfrage.md:52: ungeprüft, einzeln zu lesen

Die folgenden drei Zeilen sind Kriterien aus dem Auftrag. Ich habe sie hier nicht selbst geprüft.

c2: nicht ausgeführt, Runner prüft

c3: nicht ausgeführt, Runner prüft. c3 (git status) wird vom Runner geprüft, hier nicht ausgeführt.

c4: nicht ausgeführt, Runner prüft

Pytest Lauf: nicht ausgeführt. Der Pytest Block im Abschnitt Testlauf stammt aus einem anderen Worktree.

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

Übernommene Ausgabe des Laufs aus einem anderen Worktree, nicht aus diesem Branch:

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

Die Ausgabe oben stammt aus einem anderen Worktree. Für diesen Branch sind die Tests nicht ausgeführt (43/1 aus anderem Worktree).

## Ergebnis

offen
