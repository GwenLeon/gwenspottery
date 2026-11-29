# Instagram Bio Entwurf

Status: Entwurf, nicht veröffentlicht. Das Veröffentlichen ist eine eigene Human Gate Karte und braucht die Freigabe von Gwen.

## Bio

```text
Handgemachte Keramik aus Hamburg
Ich töpfere die Kollektion An der Nordsee in Schilfgrün
Schreib mir per DM oder E Mail, wenn dir ein Stück gefällt.
```

- Länge: 148 Zeichen mit Zeilenumbrüchen, 146 ohne. Limit 150. Die Zahl ist von Hand gezählt, der Test prüft sie.
- Ort: nur Hamburg.
- Aufforderung: Schluss mit der Nachricht per DM oder E Mail.
- Der Link steht im Linkfeld, nicht im Bio Text. Damit bleibt die Aufforderung am Schluss.

## Name Feld

- Vorschlag: Gwens Pottery Keramik Hamburg (29 Zeichen)
- Quelle: MARKETING/AUDIT_INSTAGRAM.md, Zeile 24 ("[Markenname] Keramik Hamburg"). MARKETING/MARKETING_PLAN.md, Abschnitt 4, enthält kein Namensfeld.
- Owner Entscheidung: Schreibweise des Markennamens festlegen. Gwens Pottery ist nur ein Vorschlag.
- Zeichenlimit des Namensfelds: unverified. Quelle leer, Prüfung im Profil durch Gwen.

## Link

- gwenspottery.de im Linkfeld.
- Quelle: MARKETING/MARKETING_PLAN.md, Abschnitt 4, Zeile 46. MARKETING/AUDIT_INSTAGRAM.md, Zeile 47, schlägt zusätzlich die Domain im Bio Text vor. Ich habe sie weggelassen, weil die Bio mit der Aufforderung enden soll und das Limit knapp ist.

## Quellen

- MARKETING/MARKETING_PLAN.md, Abschnitt 4, Zeilen 42 bis 46: Bio Vorschlag und Link. Zeile 43 ("Handgetöpfertes Geschirr aus Hamburg") gab die Richtung vor, Zeile 45 ("Anfragen per Nachricht") die Aufforderung.
- MARKETING/AUDIT_INSTAGRAM.md, Zeile 24: Namensvorschlag. Zeile 36: Aufforderung "Schreib mir eine Nachricht". Zeile 40: Länge und Limit.
- MARKETING/KEYWORDS_LOKAL.md, Zeile 17 (Nr 1, "handgemachte Keramik Hamburg kaufen"): Grundlage für die erste Zeile. Nur diese Zeile ist verwendet.
- CLAUDE.md, Abschnitt Brand Kontext: Schilfgrün als Glasur, Ich Form, du Form. Die Kollektion steht dort als Sylt (siehe offene Punkte).
- Auftragstext: Hamburg als einziger Ort, An der Nordsee, Limit 150, Aufforderung am Schluss.
- MARKETING/TEXTE_GOOGLE_INSTAGRAM.md: gibt es im Repo nicht, daher nicht genutzt.

## Offene Punkte vor der Human Gate Karte

- Kollektion: CLAUDE.md nennt die aktuelle Kollektion Sylt, der Plan und der Auftrag nennen An der Nordsee. Mit Gwen klären, welcher Name im Profil steht.
- Schreibweise des Markennamens im Namensfeld (Owner Entscheidung).
- Zeichenlimit des Namensfelds: unverified.

## Prüfungen (Constraint Self Check)

constraints.yaml ist im Repo nicht vorhanden (git ls-files und Dateisuche ohne Treffer). Deshalb habe ich die sieben Regel IDs aus dem Auftrag von Hand am Text geprüft:

- no_private_address: ok. Nur Hamburg als Ort, keine Postleitzahl, keine Hausnummer.
- delivery_hamburg_only: ok. Die Bio sagt nichts zur Übergabe, nur Hamburg steht als Ort.
- fixed_prices: ok. Kein Preis im Bio Text, keine Preisaussage in diesem Entwurf.
- no_platform_automation: ok. Nur ein Entwurf, nichts wird verbunden oder gesendet.
- external_publish: ok. Nichts ist veröffentlicht, dafür ist die Human Gate Karte nötig.
- ad_spend: ok. Keine Anzeige, keine Kosten.
- brand_voice: ok. Deutsch, Ich Form in Zeile 2, du Form und mir in Zeile 3, keine Gedankenstriche als Satzzeichen im Text.

Automatisierte Prüfung: tests/test_instagram_bio.py. Ausführung: `python3 -I -m unittest tests/test_instagram_bio.py`. Status: nicht ausgeführt, weil die Shell in dieser Sitzung gesperrt war.
