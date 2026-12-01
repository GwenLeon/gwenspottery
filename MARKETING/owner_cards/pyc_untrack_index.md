# Owner Karte: zwei pyc Dateien aus dem Git Index nehmen

**Status:** wartet auf Owner

## Worum es geht

Ich möchte zwei kompilierte Python Dateien aus dem Git Index nehmen, damit sie nicht mehr versioniert werden. Die Dateien bleiben dabei auf deiner Festplatte. Ich habe den Befehl nicht ausgeführt, weil die Rechteprüfung ihn dreimal abgelehnt hat. Deshalb brauche ich dich dafür.

## Befehl

Im Repo `/Users/gwen/Documents/Claude/gwenspottery` ausführen:

```
git rm --cached -- MARKETING/report/__pycache__/weekly_report.cpython-313.pyc tests/__pycache__/test_weekly_report.cpython-313-pytest-9.1.1.pyc
```

Der Befehl kommt ohne `-f` aus. So bleiben die Dateien auf der Platte erhalten.

## Prüfung danach

1. `git ls-files '*.pyc'` gibt nichts aus. Die Ausgabe muss leer sein.
2. `git status --short` zeigt nur diese zwei gestagten Löschungen und sonst nichts.

## Was ich nicht tue

Ich committe nichts und pushe nichts. Das übernimmt die Fabrik oder du.

## Wartet darauf

Diese zwei Aufgaben brauchen den bereinigten Index. Bis dahin sind sie als wartet auf Owner markiert:

- `req-pyc-untrack-website`: wartet auf Owner
- `req-draft-lint-integrate`: wartet auf Owner

Alle anderen Aufgaben laufen weiter.
