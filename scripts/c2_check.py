#!/usr/bin/env python3
"""Prüft Entwürfe gegen die Muster aus constraints.yaml.

Aufruf:
    python scripts/c2_check.py --constraints PFAD/constraints.yaml DATEI [DATEI ...]

Erwartetes Schema der constraints.yaml:

    rules:
      - id: fixed_prices
        patterns:
          - "Muster"        # Liste oder einzelner String

Jedes Muster ist ein regulärer Ausdruck ohne Beachtung der Groß und Kleinschreibung.

Ausgabe: pro Treffer eine Zeile Datei:Zeile:Regel-ID. Das Auslösewort wird
nie ausgegeben.

Exitcodes:
    0  alle Dateien sind sauber
    1  mindestens ein Treffer
    2  fehlende oder unlesbare Eingabe (Datei, constraints.yaml, Schema)
"""

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - reported as input error below
    yaml = None

EXIT_CLEAN = 0
EXIT_HIT = 1
EXIT_INPUT_ERROR = 2


class InputError(Exception):
    """Eingabe fehlt oder ist unbrauchbar. Die Meldung enthält nie ein Muster."""


def load_rules(constraints_path):
    """Liest die Regeln als Liste von (Regel-ID, kompilierte Muster)."""
    if yaml is None:
        raise InputError("PyYAML ist nicht installiert")
    path = Path(constraints_path)
    if not path.is_file():
        raise InputError(f"constraints.yaml nicht gefunden: {constraints_path}")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as exc:
        raise InputError(f"constraints.yaml nicht lesbar: {constraints_path}") from exc

    if not isinstance(data, dict) or not isinstance(data.get("rules"), list):
        raise InputError("constraints.yaml hat kein Feld 'rules' als Liste")

    rules = []
    for entry in data["rules"]:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            raise InputError("eine Regel hat kein Feld 'id' als Text")
        raw = entry.get("patterns") or []
        if isinstance(raw, str):
            raw = [raw]
        if not isinstance(raw, list) or not all(isinstance(item, str) for item in raw):
            raise InputError(f"Regel {entry['id']}: 'patterns' muss Text oder Liste sein")
        compiled = []
        for item in raw:
            if not item:
                continue
            try:
                compiled.append(re.compile(item, re.IGNORECASE))
            except re.error as exc:
                # Die Meldung nennt nur die Regel, nie das Muster selbst.
                raise InputError(f"Regel {entry['id']}: ungültiges Muster") from exc
        rules.append((entry["id"], compiled))
    return rules


def check_file(file_path, rules):
    """Gibt je Zeile und Regel höchstens einen Treffer als Datei:Zeile:Regel-ID aus."""
    try:
        text = Path(file_path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise InputError(f"Datei nicht lesbar: {file_path}") from exc

    hits = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for rule_id, patterns in rules:
            if any(pattern.search(line) for pattern in patterns):
                hits.append(f"{file_path}:{lineno}:{rule_id}")
    return hits


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prüft Entwürfe gegen constraints.yaml.")
    parser.add_argument("--constraints", required=True, help="Pfad zu constraints.yaml")
    parser.add_argument("files", nargs="+", help="zu prüfende Dateien")
    args = parser.parse_args(argv)

    try:
        rules = load_rules(args.constraints)
        for file_path in args.files:
            if not Path(file_path).is_file():
                raise InputError(f"Datei nicht gefunden: {file_path}")
        hits = []
        for file_path in args.files:
            hits.extend(check_file(file_path, rules))
    except InputError as exc:
        print(f"c2_check: {exc}", file=sys.stderr)
        return EXIT_INPUT_ERROR

    for hit in hits:
        print(hit)
    return EXIT_HIT if hits else EXIT_CLEAN


if __name__ == "__main__":
    sys.exit(main())
