# Prüfung der Weihnachtsentwürfe

Ich prüfe hier nur die Form der fünf Weihnachtsentwürfe gegen die Regeln aus constraints.yaml, nicht ob der Inhalt stimmt. Geprüft am 08.12.2026 mit einer Textsuche nach Strichen, Beträgen in EUR, Wörtern zu Adresse und Lieferung, Freigabe und Werbung. Jede Zeile nennt Datei, Regel ID und Ergebnis. Zeilenangaben habe ich mit der Suche nachgesehen.

Ergebnisse: ok, FAIL.

## Prüfzeilen

weihnachten_ideen.md brand_voice: ok
weihnachten_ideen.md fixed_prices: ok, kein Betrag in EUR genannt
weihnachten_ideen.md delivery_hamburg_only: ok
weihnachten_ideen.md no_private_address: ok
weihnachten_ideen.md external_publish: ok, Zeile 3 sagt, dass nichts veröffentlicht oder geplant ist
weihnachten_ideen.md ad_spend: ok, kein Werbebetrag
weihnachten_ideen.md no_platform_automation: ok

weihnachten_owner_liste.md brand_voice: ok
weihnachten_owner_liste.md fixed_prices: ok, kein Betrag in EUR genannt
weihnachten_owner_liste.md delivery_hamburg_only: ok
weihnachten_owner_liste.md no_private_address: ok
weihnachten_owner_liste.md external_publish: ok, Zeile 28 sagt, dass Gwen jede Veröffentlichung selbst freigibt
weihnachten_owner_liste.md ad_spend: ok, Zeile 9 fragt nur nach Gwens Zahl, kein Betrag vorgegeben
weihnachten_owner_liste.md no_platform_automation: ok

weihnachten_plan.md brand_voice: FAIL, die Kennungen der offenen Punkte in Zeilen 7, 8 und 9 enthalten einen Bindestrich, der Verweis in Zeile 24 ebenso
weihnachten_plan.md fixed_prices: ok, kein Betrag in EUR genannt
weihnachten_plan.md delivery_hamburg_only: ok, Zeile 24 sagt persönlich geliefert in Hamburg
weihnachten_plan.md no_private_address: ok
weihnachten_plan.md external_publish: ok, Zeile 3 sagt, dass nichts veröffentlicht oder eingeplant ist
weihnachten_plan.md ad_spend: ok, Zeile 33 verlangt Gwens Freigabe für den Anzeigentest
weihnachten_plan.md no_platform_automation: ok

weihnachten_texte_a.md brand_voice: ok
weihnachten_texte_a.md fixed_prices: ok, nur 15 EUR, 20 EUR und 350 EUR in Zeilen 19, 27, 43 und 51
weihnachten_texte_a.md delivery_hamburg_only: ok, Zeilen 43 und 51 sagen persönlich in Hamburg
weihnachten_texte_a.md no_private_address: ok, nur Hamburg genannt
weihnachten_texte_a.md external_publish: ok, Zeile 3 sagt, dass Gwen jeden Beitrag freigibt
weihnachten_texte_a.md ad_spend: ok, kein Werbebetrag
weihnachten_texte_a.md no_platform_automation: ok, Gwen postet selbst laut Zeile 3

weihnachten_texte_b.md brand_voice: ok
weihnachten_texte_b.md fixed_prices: ok, nur 15 EUR, 20 EUR und 350 EUR in Zeilen 25 und 36
weihnachten_texte_b.md delivery_hamburg_only: ok, Zeilen 25 und 36 sagen persönlich geliefert in Hamburg
weihnachten_texte_b.md no_private_address: ok, nur Hamburg genannt
weihnachten_texte_b.md external_publish: ok, Zeile 3 sagt, dass nichts veröffentlicht oder geplant ist
weihnachten_texte_b.md ad_spend: ok, kein Werbebetrag
weihnachten_texte_b.md no_platform_automation: ok

## Zusammenfassung

35 Prüfzeilen, davon 34 ok und 1 FAIL (weihnachten_plan.md brand_voice).

## Übergabe

Offene Aufgabe für Gwen oder eine eigene Aufgabe für weihnachten_plan.md: In den Kennungen der drei offenen Punkte in Zeilen 7, 8 und 9 den Bindestrich nach dem q ersetzen, zum Beispiel durch einen Unterstrich, und den Verweis in Zeile 24 gleich anpassen. Die Liste OPEN_IDS in tests/test_weihnachten_plan.py muss dann mitgeändert werden. Diese Prüfung ändert den Plan nicht, weil er außerhalb ihres Auftrags liegt.
