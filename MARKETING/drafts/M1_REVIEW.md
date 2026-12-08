# M1 Review der Textentwürfe

Interne QA Tabelle, wird nicht veröffentlicht. Geprüft sind alle fünf Entwürfe in MARKETING/drafts, jede Datei vollständig, Zeile für Zeile.

## Regeln

| Spalte | Regel ID | Prüfung |
|---|---|---|
| R1 | no_private_address | Keine Straße, keine Hausnummer, keine Postleitzahl, kein Stadtteil. Nur Hamburg. |
| R2 | delivery_hamburg_only | Übergabe nur persönlich in Hamburg, außerhalb eine freundliche Absage. |
| R3 | fixed_prices | Nur die Beträge 350 €, 15 € und 20 €. |
| R4 | fixed_prices | Kein Wort aus der Preisliste der Regel, auch nicht in Notizen und auch nicht verneint. |
| R5 | brand_voice | Keine Striche als Satzzeichen. |
| R6 | brand_voice | Die Glasurfarbe heißt immer Schilfgrün. |
| R7 | brand_voice | Ich Form aus Gwens Sicht, Ansprache mit du. |
| R8 | forbidden_terms | Keine ausgeschlossenen Kanäle und Plattformen. Diese ID steht nicht in der Liste der Projektregeln, die Entwürfe nutzen sie in ihrer Selbstprüfung. Ich übernehme sie für diese Spalte. |

## Ergebnis

| Datei | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
|---|---|---|---|---|---|---|---|---|
| instagram_bio.md | ok | ok | ok | ok | ok | ok | ok | ok |
| google_beschreibung.md | ok | ok | ok | ok | ok | ok | ok | ok |
| google_produkte.md | ok | ok | ok | ok | ok | ok | ok | ok |
| google_posts.md | ok | ok | ok | FAIL google_posts.md:81, Zitat "fixed_prices: ok, nur 350 €, 15 € und 20 €, keine N…", das letzte Wort steht in der Liste der Regel. Fix: Zeile kürzen auf "- fixed_prices: ok, nur 350 €, 15 € und 20 €" | ok | ok | ok | ok |
| faq.md | ok | ok | ok | ok | ok | ok | ok | ok |

## Hinweise

- google_posts.md R5: Die Bindestriche in den Fotonamen in Zeile 12, 27, 42 und 57 gehören zum Dateinamen, die Zeilen mit drei Strichen sind Markdown Trennlinien. Beides sind keine Satzzeichen, daher ok.
- faq.md:21 erneut geprüft: E Mail, Telefon und Instagram als Weg für Anfragen, keine Adresse, kein Strich. ok.
- E Mail in instagram_bio.md:10 und :15, google_produkte.md:16, :30, :44 und faq.md:21 ist ohne Strich geschrieben. ok.
- Übergabe: constraints.yaml liegt weder im Repo noch im Projektordner. Geprüft wurde gegen die Regeln aus dem Auftrag. Ein Runner kann die Tabelle später mit den Mustern aus der Datei abgleichen.

## Fehlerliste

1. google_posts.md:81, R4 fixed_prices. Das letzte Wort der Zeile streichen, wie in der Tabelle angegeben.
