# Plan 001: Ausleihe mit Frist

## Technik
- Python 3.9+, nur Standardbibliothek (Verfassung Regel 2).
- Daten im Speicher (Klasse `Verleih`), Datum mit `datetime.date`.
- Tests mit `unittest`.

## Aufbau
- `verleih/ausleihe.py`
  - `LEIHFRIST_TAGE = 14`, `HOECHSTENS_PRO_MITGLIED = 2`
  - `class Verleih` mit `ausleihen(werkzeug, mitglied, am)`,
    `zurueckgeben(werkzeug)` und `ueberfaellige(heute)`
  - `class AusleiheAbgelehnt(Exception)` für A2 und A3
- `tests/test_ausleihe.py`: ein Test je Akzeptanzkriterium

## Warum so
- Keine Datenbank: die Spec verlangt keine dauerhafte
  Speicherung (bewusst klein).
