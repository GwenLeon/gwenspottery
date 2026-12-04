# Wöchentlicher Ablauf mit Freigabefenster

Stand: 04.12.2026

Dieser Ablauf gilt für die drei Instagram Beiträge pro Woche aus dem Redaktionskalender (MARKETING/drafts/m2_calendar.md). Veröffentlicht wird am Dienstag, Donnerstag und Samstag, wie im Warteschlangenplan (MARKETING/drafts/m2_queue_plan.md).

Kein Beitrag wird ohne deine Entscheidung veröffentlicht, eingeplant oder gesendet. Der Fokus dieses Ablaufs liegt deshalb auf dem Zustand wartet auf Freigabe.

## Zustände eines Beitrags

* Entwurf: Der Marketing Agent hat Text, Hashtags, Alt Text und Termin angelegt. Der Beitrag ist noch nicht bei dir.
* wartet auf Freigabe: Der Wochenbatch liegt bei dir. Nur du entscheidest.
* freigegeben: Du hast A eingetragen. Du planst den Beitrag am Montag ein.
* überarbeiten: Du hast B eingetragen. Der Agent überarbeitet ihn bis Freitag und setzt ihn zurück auf wartet auf Freigabe.
* abgelehnt: Du hast C eingetragen. Der Beitrag fällt aus.
* offen: Bis Sonntag 20:00 Uhr fehlt eine Entscheidung. Der Beitrag wird nicht eingeplant und fällt aus der Woche.
* eingeplant und veröffentlicht: Du hast den Beitrag in Meta Business Suite eingeplant, und er ist zum Termin erschienen.

## Entscheidung zum Freigabefenster

Das Freigabefenster öffnet am Mittwoch, sobald der Wochenbatch für die nächste Woche angelegt ist. Es schließt am Sonntag um 20:00 Uhr.

Die Warteschlange wird am Montag gefüllt, nicht am Mittwoch. Bis Montag 12:00 Uhr sind alle freigegebenen Beiträge der Woche in Meta Business Suite eingeplant. Damit geht der Dienstagsbeitrag nie raus, bevor er eingeplant ist. Das Wochenende bleibt dir zum Prüfen, und der Montagvormittag reicht zum Einplanen.

## Ablauf nach Wochentag

| Tag | Schritt | Zuständig | Ausgabedatei |
|---|---|---|---|
| Montag | Freigegebene Beiträge der Woche bis 12:00 Uhr in Meta Business Suite einplanen. Danach die Wochenzahlen aus Instagram Insights als CSV exportieren. | Gwen | MARKETING/drafts/weekly/KW_JJJJ_WW.md (Status eingeplant) und MARKETING/report/eingabe_KW_JJJJ_WW.csv |
| Dienstag | Beitrag 1 (Reel) erscheint zum eingeplanten Termin. Gwen prüft, dass er live ist. | Gwen | MARKETING/drafts/weekly/KW_JJJJ_WW.md (Status veröffentlicht) |
| Mittwoch | Wochenbatch für die nächste Woche anlegen. Alle drei Beiträge stehen auf wartet auf Freigabe. Das Freigabefenster öffnet. | Marketing Agent | MARKETING/drafts/weekly/KW_JJJJ_WW.md (KW_JJJJ_WW ist die Woche, in der die Beiträge erscheinen) |
| Donnerstag | Wochenbatch prüfen und pro Beitrag eine Entscheidung eintragen: A, B oder C. Beitrag 2 (Foto) erscheint zum eingeplanten Termin. | Gwen | MARKETING/drafts/weekly/KW_JJJJ_WW.md (Feld Entscheidung) |
| Freitag | Beiträge mit Entscheidung B einarbeiten und zurück auf wartet auf Freigabe setzen. Rückfragen zu offenen Punkten an CEO Agent melden. | Marketing Agent | MARKETING/drafts/weekly/KW_JJJJ_WW.md |
| Samstag | Beitrag 3 (Story) erscheint zum eingeplanten Termin. | Gwen | MARKETING/drafts/weekly/KW_JJJJ_WW.md (Status veröffentlicht) |
| Sonntag | Freigabefenster schließt um 20:00 Uhr. Fehlende Entscheidungen bleiben offen und werden nicht eingeplant. Der Marketing Agent meldet die offenen Punkte am Montag an CEO Agent. | Gwen (Entscheidung) und Marketing Agent (Meldung) | MARKETING/drafts/weekly/KW_JJJJ_WW.md (Feld Entscheidung) |

Der Ordner MARKETING/drafts/weekly/ wird beim ersten Lauf angelegt. Die Vorlage für jeden Beitrag steht in MARKETING/drafts/owner_setup/approval_batch_template.md.

## Erinnerungen

Gwen setzt sich selbst zwei Kalendereinträge. Der Agent legt sie nicht an.

* Mittwoch 09:00 Uhr: Wochenbatch prüfen.
* Sonntag 18:00 Uhr: Freigabefenster schließt um 20:00 Uhr.

## Wochenbericht: was er misst

Der Bericht gilt für eine Erscheinungswoche und wird am Montag nach dem Einplanen erstellt. Er zählt drei Dinge.

* Veröffentlichte Beiträge: Anzahl der Beiträge mit Status veröffentlicht. Soll ist 3.
* Entscheidungen je Status: Anzahl der Beiträge mit freigegeben, überarbeiten, abgelehnt und offen. Die Zählung kommt aus dem Wochenbatch.
* Reichweite: Der Wert Reichweite je Woche aus Instagram Insights in Meta Business Suite. Quelle ist das eigene Konto. Gwen exportiert die Zahlen selbst als CSV. Es gibt kein Tracking Skript auf der Website und keine personenbezogenen Daten. Die Bezeichnung Reichweite in der App bitte prüfen (bitte in der App prüfen).

Die CSV Spalten folgen dem Skript MARKETING/report/weekly_report.py: week_start, reach, profile_visits, followers, dms, enquiries, ad_cost_eur.

Befehl für den Bericht:

python3 MARKETING/report/weekly_report.py MARKETING/report/eingabe_KW_JJJJ_WW.csv MARKETING/report/KW_JJJJ_WW.md

Handoff: Der Skriptlauf wurde in diesem Lauf nicht ausgeführt. Gwen oder ein Runner Task führt ihn aus. Die Zählung der Entscheidungen je Status ist noch nicht im Skript enthalten und wird separat ergänzt.
