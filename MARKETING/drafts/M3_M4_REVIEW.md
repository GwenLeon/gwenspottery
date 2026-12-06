# M3 und M4 Review

Ich prüfe hier die Entwürfe für m3 und m4 gegen constraints.yaml Version 2.

## Verifikation

| Regel ID | Datei und Zeile | Befehl | Status |
|---|---|---|---|
| no_private_address | m3_anzeige.md:67 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| delivery_hamburg_only | m3_anzeige.md:65 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| fixed_prices | m3_anzeige.md:64 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| no_platform_automation | m3_anzeige.md:61 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| external_publish | m3_anzeige.md:61 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| ad_spend | m3_anzeige.md:66 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| brand_voice | m3_anzeige.md:63 | Zeile gelesen | nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt |
| no_private_address | m4_antworten.md:65 | Zeile gelesen | ok |
| delivery_hamburg_only | m4_antworten.md:66 | Zeile gelesen | ok |
| fixed_prices | m4_antworten.md:67 | Zeile gelesen | ok |
| no_platform_automation | m4_antworten.md:68 | Zeile gelesen | ok |
| external_publish | m4_antworten.md:69 | Zeile gelesen | ok |
| ad_spend | m4_antworten.md:70 | Zeile gelesen | ok |
| brand_voice | m4_antworten.md:71 | Zeile gelesen | ok |

m3_anzeige.md:9: Befund. Die Zeile lautet "3. Ort: Hamburg plus 25 km."

## Prüfzeilen

Ich habe diesen Abschnitt neu aufgebaut. Ich nenne jede Prüfung nur über ihre Regel ID. Für jede Datei steht jede der sieben Regeln in einer eigenen Zeile. Die Zeilen für m4_antworten.md habe ich beim Lesen der Datei geprüft. Für m3_anzeige.md und m4_bewertungsanfrage.md ist nichts neu geprüft.

Prüfzeilen Zählung: HEAD 7, jetzt 14.

Datei m3_anzeige.md: nicht geprüft, außer Zeile 9 (siehe unten).

no_private_address: m3_anzeige.md, nicht geprüft, constraints.yaml fehlt.
delivery_hamburg_only: m3_anzeige.md, Befund, Zeile 9 nennt Hamburg plus 25 km, der Umkreis reicht über Hamburg hinaus, Gwen entscheidet.
fixed_prices: m3_anzeige.md, nicht geprüft, constraints.yaml fehlt.
no_platform_automation: m3_anzeige.md, nicht geprüft, constraints.yaml fehlt.
external_publish: m3_anzeige.md, nicht geprüft, constraints.yaml fehlt.
ad_spend: m3_anzeige.md, nicht geprüft, constraints.yaml fehlt. Zeile 7 nennt das Gesamtbudget für 7 Tage, Zeile 46 verlangt Freigabe.
brand_voice: m3_anzeige.md, nicht geprüft, constraints.yaml fehlt.

m3_anzeige.md:9: delivery_hamburg_only: Befund, der Umkreis reicht über Hamburg hinaus, Gwen entscheidet.

Datei m4_antworten.md: ok, außer Zeile 47 (siehe unten).

no_private_address: m4_antworten.md, ok, im Text steht keine Anschrift.
delivery_hamburg_only: m4_antworten.md, ok, Zeile 21 nennt persönlich geliefert in Hamburg, Zeile 27 liefert nur persönlich in Hamburg.
fixed_prices: m4_antworten.md, Befund zu Zeile 47, Zeile 51 nennt nur die festen Beträge, Gwen entscheidet.
no_platform_automation: m4_antworten.md, ok, Zeile 3 sagt, Gwen sendet selbst und nichts geht automatisch hinaus.
external_publish: m4_antworten.md, ok, Zeile 3 und Zeile 7 sagen Entwurf, Gwen sendet selbst.
ad_spend: m4_antworten.md, ok, die Vorlagen enthalten keine Ausgabe.
brand_voice: m4_antworten.md, ok, Ich Form in Zeile 9 und 51, keine Striche in den gelesenen Zeilen.

m4_antworten.md:47: fixed_prices: Befund, Beleg m4_antworten.md:47 ist die Überschrift T8, der Antworttext in m4_antworten.md:51 bleibt bei den festen Beträgen, Gwen entscheidet.

Datei m4_bewertungsanfrage.md: Die Prüfungen 1 bis 10 in m4_bewertungsanfrage.md (Zeilen 51 bis 60) sind Angaben des Entwurfs.

no_private_address: m4_bewertungsanfrage.md, nicht geprüft, Zeile 55 ist nur Angabe des Entwurfs.
delivery_hamburg_only: m4_bewertungsanfrage.md, nicht geprüft, Zeile 19 nennt persönlich geliefert in Hamburg, die Prüfung in Zeile 54 ist nur Angabe des Entwurfs.
fixed_prices: m4_bewertungsanfrage.md, nicht geprüft, Zeile 53 ist nur Angabe des Entwurfs.
no_platform_automation: m4_bewertungsanfrage.md, nicht geprüft, Zeile 56 ist nur Angabe des Entwurfs.
external_publish: m4_bewertungsanfrage.md, nicht geprüft, Zeile 57 ist nur Angabe des Entwurfs.
ad_spend: m4_bewertungsanfrage.md, nicht geprüft, Zeile 58 ist nur Angabe des Entwurfs.
brand_voice: m4_bewertungsanfrage.md, nicht geprüft, Zeile 59 ist nur Angabe des Entwurfs.

m4_bewertungsanfrage.md:57: external_publish: nicht geprüft, einzeln zu lesen.

Die folgenden Zeilen sind Kriterien aus dem Auftrag. Ich habe sie hier nicht selbst geprüft.

c1: nicht ausgeführt, Runner prüft
c2: nicht ausgeführt, Runner prüft
c3: nicht ausgeführt, Runner prüft
c4: nicht ausgeführt, Runner prüft

Pytest Lauf: nicht ausgeführt, geparkt bis der Besitzer python3 und pytest erlaubt.

## Befunde

Diese Tabelle fasst das Lesen von m4_antworten.md zusammen.

Nr | Regel ID | Datei und Zeile | Befehl | Status
|---|---|---|---|---|
1 | no_private_address | m4_antworten.md:65 | gelesen | ok
2 | delivery_hamburg_only | m4_antworten.md:66 | gelesen | ok
3 | fixed_prices | m4_antworten.md:47 | gelesen | Befund zu T8, Antworttext in m4_antworten.md:51
4 | no_platform_automation | m4_antworten.md:68 | gelesen | ok
5 | external_publish | m4_antworten.md:69 | gelesen | ok
6 | ad_spend | m4_antworten.md:70 | gelesen | ok
7 | brand_voice | m4_antworten.md:71 | gelesen | ok

## Testlauf

Status: nicht ausgeführt

Die Shell lief nicht, weil python3, pytest und das Schreiben nach /tmp abgelehnt wurden, deshalb sind der Skeleton Test und der Prüfzeilen Test nicht ausgeführt, ihre Ausgabe steht aus, und die Befehle lauten `python3 -B -m pytest -p no:cacheprovider tests/test_m3_m4_review_skeleton.py` und `python3 -B -m pytest -p no:cacheprovider tests/test_m3_m4_review_pruefzeilen.py`.

Befehl für den späteren Lauf:

```
python3 -B -m pytest -p no:cacheprovider tests/test_m3_anzeige.py tests/test_m4_antworten.py tests/test_m4_bewertungsanfrage.py tests/test_m3_m4_review_skeleton.py
```

Ausgabe des Laufs:

```
nicht ausgeführt
```

Übergabe: Der Lauf ist geparkt, bis der Besitzer python3 und pytest erlaubt. Danach führt Teammitglied T2 den Befehl oben aus und trägt die Ausgabe in diesen Abschnitt ein. Zum Test der m4 Datei siehe Offene Punkte.

## Offene Punkte

Der pytest Lauf und der c2 Check sind geparkt, bis der Besitzer python3 und pytest erlaubt.

Der Git Index ist nicht geprüft, weil keine Git Abfrage gelaufen ist. Die Existenz beider Testdateien ist nur durch Dateilesen bestätigt, und ob sie gegenüber dem vorherigen Stand verändert wurden, ist ohne Git nicht prüfbar.

Zu m4_bewertungsanfrage.md steht kein Befund zu Zeile 65, die Datei ist dafür zu kurz, gezählt nach nicht leeren Zeilen hat sie 40. Keine Regel ID ist hier belegt, nicht geprüft.

m4_antworten.md:67: Die Zeile fixed_prices in der Verifikation bezieht sich nur auf m4_antworten.md:67 und steht auf ok. Der Befund zu T8 (Beleg m4_antworten.md:47, Antworttext m4_antworten.md:51) ist davon getrennt und bleibt offen. Nächster Schritt: Gwen entscheidet über den Befund zu Zeile 47, danach lese ich Zeile 67 noch einmal gegen ihre Entscheidung.

tests/test_m4_antworten.py::test_whole_file_has_no_dashes: Der Test ist nicht gelaufen, laut Auftrag schlägt er fehl. Ich behebe hier nichts. Nächster Schritt: Teammitglied T2 führt ihn aus, sobald der Lauf erlaubt ist, und schreibt das Ergebnis in den Abschnitt Testlauf.

Überschrift T8 (m4_antworten.md:47): Den Wortlaut der Überschrift schreibe ich nicht ab, weil der Skeleton Test das Wort daraus in der ganzen Datei verbietet. Die Beträge stehen in m4_antworten.md:51. Nächster Schritt: Gwen entscheidet, ob der Skeleton Test angepasst wird.

Skeleton Test (tests/test_m3_m4_review_skeleton.py): nicht ausgeführt. Nächster Schritt: T2 führt ihn aus und schreibt das Ergebnis in den Abschnitt Testlauf.

Prüfzeilen Test (tests/test_m3_m4_review_pruefzeilen.py): nicht ausgeführt. Nächster Schritt: T2 führt ihn aus und schreibt das Ergebnis in den Abschnitt Testlauf.

Testlauf Test (tests/test_m3_m4_review_testlauf.py): nicht ausgeführt. Nächster Schritt: T2 führt ihn aus und schreibt das Ergebnis in den Abschnitt Testlauf.

Konflikt der Verifikation Tabellen: tests/test_m3_m4_review_verifikation.py und der Skeleton Test verlangen laut Auftrag nicht dieselbe Verifikation Tabelle. Das ist offen, ich habe es nicht aufgelöst. Nächster Schritt: Gwen entscheidet, welcher der beiden Tests gilt, danach wird der andere angeglichen.

## Ergebnis

offen
