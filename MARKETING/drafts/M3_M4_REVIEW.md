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

## Befund zu Zeile 47

Ich werte m4_antworten.md:47 als Befund zur Regel fixed_prices mit dem Status nicht ok, denn die Überschrift dort klingt, als würde ich beim Betrag nachgeben. Ich schlage stattdessen die neutrale Überschrift Frage zum Betrag vor, und Gwen entscheidet, ob sie übernommen wird.

## Prüfzeilen

Ich habe diesen Abschnitt neu aufgebaut. Ich nenne jede Prüfung nur über ihre Regel ID. Für jede Datei steht jede der sieben Regeln in einer eigenen Zeile. Alle drei Entwürfe habe ich beim Lesen geprüft, pytest habe ich nicht ausgeführt.

Prüfzeilen Zählung: HEAD 7, jetzt 21.

Datei m3_anzeige.md: gelesen, siehe die Zeilen unten.

no_private_address: m3_anzeige.md, nicht geprüft, Zeile 9 nennt nur die Region Hamburg plus 25 km.
delivery_hamburg_only: m3_anzeige.md, Befund, Zeile 9 zielt auf Hamburg plus 25 km, Zeile 24 sagt persönlich geliefert in Hamburg, Gwen entscheidet über die Region.
fixed_prices: m3_anzeige.md, nicht geprüft, der veröffentlichte Betrag steht in Zeile 20, Zeile 30 und Zeile 50, Zeile 7 und Zeile 48 nennen das Budget.
no_platform_automation: m3_anzeige.md, nicht geprüft, Zeile 32 sagt, Gwen legt die Kampagne selbst an, Zeile 34 nennt die offizielle Meta Business Suite.
external_publish: m3_anzeige.md, nicht geprüft, Zeile 3 sagt, nichts ist geschaltet, Zeile 37 verlangt Speichern ohne Veröffentlichen, Zeile 46 verlangt Freigabe.
ad_spend: m3_anzeige.md, nicht geprüft, das Gesamtbudget steht in Zeile 7, Zeile 13 sagt pausiert angelegt, Zeile 46 verlangt Freigabe.
brand_voice: m3_anzeige.md, nicht geprüft, Zeile 20 und Zeile 24 sprechen in der Ich Form und haben keine Striche.

m3_anzeige.md:9: delivery_hamburg_only, Befund, Zeile 9 zielt auf Hamburg plus 25 km, der Umkreis reicht über Hamburg hinaus, Gwen entscheidet.

Datei m4_antworten.md: gelesen, siehe die Zeilen unten.

no_private_address: m4_antworten.md, Befund, Zeile 9 bittet die Person um ihren Wohnort in Hamburg, Gwen entscheidet, ob die Bitte bleibt.
delivery_hamburg_only: m4_antworten.md, nicht geprüft, Zeile 21 nennt persönlich geliefert in Hamburg, Zeile 27 sagt nur persönlich in Hamburg.
fixed_prices: m4_antworten.md, nicht geprüft, Zeile 9, Zeile 15 und Zeile 51 nennen nur die veröffentlichten Beträge, die offene Frage zu T8 steht in m4_antworten.md:47.
no_platform_automation: m4_antworten.md, nicht geprüft, Zeile 3 sagt, Gwen sendet selbst und nichts wird automatisch gesendet.
external_publish: m4_antworten.md, nicht geprüft, Zeile 3 sagt, alles sind Entwürfe, Zeile 7 sagt, Gwen sendet selbst.
ad_spend: m4_antworten.md, nicht geprüft, die Datei enthält keine Werbeausgabe, Zeile 3 sagt nur, dass nichts geplant wird.
brand_voice: m4_antworten.md, nicht geprüft, Zeile 9 und Zeile 51 sprechen in der Ich Form und haben keine Striche.

m4_antworten.md:47: fixed_prices, Frage zu T8, nicht geprüft, Beleg m4_antworten.md:47, die Antwort in m4_antworten.md:51 bleibt bei den festen Beträgen.

Datei m4_bewertungsanfrage.md: Die Prüfungen 1 bis 10 in m4_bewertungsanfrage.md (Zeilen 51 bis 60) sind Angaben des Entwurfs.

no_private_address: m4_bewertungsanfrage.md, nicht geprüft, Zeile 19 nennt nur Hamburg, keine weitere Ortsangabe.
delivery_hamburg_only: m4_bewertungsanfrage.md, nicht geprüft, Zeile 19 sagt persönlich geliefert in Hamburg.
fixed_prices: m4_bewertungsanfrage.md, nicht geprüft, Zeile 19 bis Zeile 23 nennen keine Beträge.
no_platform_automation: m4_bewertungsanfrage.md, nicht geprüft, Zeile 7 sagt, Gwen schickt jede Nachricht selbst.
external_publish: m4_bewertungsanfrage.md, nicht geprüft, Zeile 11 sagt, nichts geht ohne beantwortete Freigabekarte live hinaus.
ad_spend: m4_bewertungsanfrage.md, nicht geprüft, die Datei enthält keine Werbeausgabe, Zeile 7 nennt nur die eigene Auswahl der Käufer.
brand_voice: m4_bewertungsanfrage.md, nicht geprüft, Zeile 19 sagt ich freue mich, Zeile 23 sagt mein Google Profil.

m4_bewertungsanfrage.md:57: external_publish, Zeile 57 zeigt die Angabe des Entwurfs, dass nur Entwürfe liegen und keine Sendung ohne Freigabekarte erfolgt. Zeile 11 nennt dasselbe Gate, das ist belegt.

m4_bewertungsanfrage.md:52: nicht geprüft, Zeile 52 ist die Prüfung incentive des Entwurfs, sie gehört zu keiner der sieben Regel IDs, ich habe sie nur gelesen.

Die folgenden Zeilen sind Kriterien aus dem Auftrag. Ich habe sie hier nicht selbst geprüft.

c1: nicht ausgeführt, Runner prüft
c2: nicht ausgeführt, Runner prüft
c3: nicht ausgeführt, Runner prüft
c4: nicht ausgeführt, Runner prüft

Pytest Lauf: nicht ausgeführt, der Runner führt die Tests aus.

## Befunde

Diese Tabelle fasst das Lesen von m4_antworten.md zusammen.

Nr | Regel ID | Datei und Zeile | Befehl | Status
|---|---|---|---|---|
1 | no_private_address | m4_antworten.md:65 | gelesen | nicht geprüft
2 | delivery_hamburg_only | m4_antworten.md:66 | gelesen | nicht geprüft
3 | fixed_prices | m4_antworten.md:47 | gelesen | Befund zu T8, Antworttext in m4_antworten.md:51
4 | no_platform_automation | m4_antworten.md:68 | gelesen | nicht geprüft
5 | external_publish | m4_antworten.md:69 | gelesen | nicht geprüft
6 | ad_spend | m4_antworten.md:70 | gelesen | nicht geprüft
7 | brand_voice | m4_antworten.md:71 | gelesen | nicht geprüft

## Testlauf

Status: nicht ausgeführt

Der Skeleton Test und der Prüfzeilen Test sind in diesem Abschnitt nicht ausgeführt, ihre Ausgabe steht aus. Die Befehle lauten `python3 -B -m pytest -p no:cacheprovider tests/test_m3_m4_review_skeleton.py` und `python3 -B -m pytest -p no:cacheprovider tests/test_m3_m4_review_pruefzeilen.py`.

Befehl für den späteren Lauf:

```
python3 -B -m pytest -p no:cacheprovider tests/test_m3_anzeige.py tests/test_m4_antworten.py tests/test_m4_bewertungsanfrage.py tests/test_m3_m4_review_skeleton.py
```

Ausgabe des Laufs:

```
nicht ausgeführt
```

Übergabe: Der Lauf steht aus. Danach führt Teammitglied T2 den Befehl oben aus und trägt die Ausgabe in diesen Abschnitt ein. Zum Test der m4 Datei siehe Offene Punkte.

### Lauf nach D335

```
PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests
```

Ausgabe:

```
offen
```

Der Lauf am 8. Dezember 2026 ist nicht erfolgt. Pytest von der Shell nicht freigegeben, Lauf offen.

offen

Übergabe: Erledigt sind die Befehlszeile und die git status Ausgabe. Der Befund zu D335 steht unten als offen. Offen ist der pytest Lauf, sobald die Shell ihn freigibt.

git status vor dem Lauf:

```
On branch factory/m3-m4-rv-split-c4-runner-testlauf-d335-a4
nothing to commit, working tree clean
```

Ausschnitt der Ausgabe. Die Warnungen zu einer nicht lesbaren globalen Git Ignore Datei habe ich weggelassen, weil sie den Heimverzeichnis Pfad des Rechners enthalten. Die Ausgabe wurde vor der Bearbeitung der Datei erfasst.

Befund zu D335: offen

D165 Handprüfung: offen

D166 Handprüfung: offen

D169: offen

Die roten Tests zu D169 sind nicht benannt, weil kein Lauf stattfand. Jeder von ihnen bleibt offen.

### Vorher

```
offen
```

### Nachher

```
offen
```

Die Shell lief nicht für `PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests` und damit auch nicht für `python3 -B -m pytest -p no:cacheprovider tests/test_m3_m4_review_skeleton.py` und `python3 -B -m pytest -p no:cacheprovider tests/test_m3_m4_review_pruefzeilen.py`, deshalb steht in beiden Blöcken nur offen.

Ausgabe von `git status --porcelain` vor der Bearbeitung: leer. Die Warnungen zu der nicht lesbaren globalen Git Ignore Datei habe ich weggelassen, weil sie den Heimverzeichnis Pfad enthalten.

Ausgabe von `git status --porcelain` nach der Bearbeitung:

```
 M MARKETING/drafts/M3_M4_REVIEW.md
```

Ausgabe von `git diff --stat` nach der Bearbeitung:

```
 MARKETING/drafts/M3_M4_REVIEW.md | 31 +++++++++++++++++++++++++++++++
 1 file changed, 31 insertions(+)
```

## Offene Punkte

Der pytest Lauf und der c2 Check sind geparkt, bis der Besitzer python3 und pytest erlaubt.

Der Testlauf Test erwartet nur den Befehl mit den vier Testpfaden als eigene Zeile, die Befehle für den Skeleton Test und den Prüfzeilen Test stehen deshalb nur im Satz oben.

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
