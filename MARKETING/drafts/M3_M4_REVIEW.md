# M3 und M4 Review

Ich prüfe hier die Entwürfe für m3 und m4 gegen constraints.yaml Version 2.

## Verifikation

Nr | Regel-ID | Datei und Zeile | Befehl | Status
|---|---|---|---|---|

## Prüfzeilen

Ich nenne jede Prüfung nur über ihre Regel ID. Für jede Datei steht jede der sieben Regeln in einer eigenen Zeile. Die Zeilen für m4_antworten.md habe ich beim Lesen der Datei geprüft. Für m3_anzeige.md und m4_bewertungsanfrage.md ist nichts neu geprüft, dort stehen die Zeilen wie zuvor.

Datei m3_anzeige:

no_private_address: nicht geprüft

delivery_hamburg_only: Befund m3_anzeige.md:9, der Umkreis reicht über Hamburg hinaus, Gwen entscheidet

fixed_prices: nicht geprüft

no_platform_automation: nicht geprüft

external_publish: nicht geprüft

ad_spend: nicht geprüft

brand_voice: nicht geprüft

Datei m4_antworten:

no_private_address: ok

delivery_hamburg_only: ok

fixed_prices: Befund m4_antworten.md:47, Frage zu T8, Antwort bleibt beim festen Betrag

no_platform_automation: ok

external_publish: ok

ad_spend: ok

brand_voice: ok

Datei m4_bewertungsanfrage:

no_private_address: nicht geprüft

delivery_hamburg_only: nicht geprüft

fixed_prices: nicht geprüft

no_platform_automation: nicht geprüft

external_publish: nicht geprüft, m4_bewertungsanfrage.md:52 einzeln zu lesen

ad_spend: nicht geprüft

brand_voice: nicht geprüft

Die folgenden Zeilen sind Kriterien aus dem Auftrag. Ich habe sie hier nicht selbst geprüft.

c2: nicht ausgeführt, Runner prüft

c3: nicht ausgeführt, Runner prüft

c4: nicht ausgeführt, Runner prüft

Pytest Lauf: nicht ausgeführt, T2 führt die Tests aus.

## Testlauf

Ausgabe des Laufs:

```
nicht ausgeführt
```

Übergabe an den Runner: Der Runner führt beide Läufe der Skeleton Prüfung mit abgeschaltetem Bytecode aus und trägt die Ausgabe in diesen Abschnitt ein. Die genaue Aufgaben ID steht im Block unten. Zum Test der m4 Datei siehe Offene Punkte.

```
m3-m4-rv-runner-final
```

## Offene Punkte

m4_antworten.md:67: Die Prüfzeile dort steht auf ok, die Prüfzeile oben zeigt dagegen einen Befund zu T8 in Zeile 47. Nächster Schritt: Gwen entscheidet über den Befund zu T8, danach wird Zeile 67 angepasst.

tests/test_m4_antworten.py::test_whole_file_has_no_dashes: Der Test ist hier nicht gelaufen. Nächster Schritt: T2 führt ihn aus.

## Ergebnis

offen
