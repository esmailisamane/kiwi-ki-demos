"""Unsere eigenen Projektregeln als Prüfprogramm (ein "Sensor" im Harness).

Jede Meldung sagt nicht nur WAS falsch ist, sondern auch WIE man es repariert –
denn der Leser dieser Meldung ist meistens der Agent.

    python werkzeuge/pruefe_regeln.py          # ganzes Projekt prüfen (Exit-Code 1 bei Fehlern)
    python werkzeuge/pruefe_regeln.py --hook   # als Claude-Code-Hook (liest JSON von stdin, Exit-Code 2 bei Fehlern)
"""

import json
import re
import sys
from pathlib import Path

# Windows: sonst alte Codepage, aus "Beträge" wird "Betr�ge".
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

PROJEKT = Path(__file__).resolve().parent.parent

KOMMAZAHL = re.compile(r"(?<![\w.])\d+\.\d+(?![\w.])")
ABSCHALTEN = re.compile(r"pytest\.mark\.(skip|xfail)|pytest\.skip\(")

HILFE_GELD = (
    "Regel GELD-1: Beträge sind ganze Cent (int), nie Kommazahlen (float).\n"
    "  So reparierst du es: 19.99 -> 1999, Prozent mit prozent_von() aus kasse/geld.py,\n"
    "  Anzeige mit euro_text(). Siehe docs/geld.md."
)
HILFE_TESTS = (
    "Regel TEST-1: Tests werden nie abgeschaltet oder gelöscht, damit sie grün werden.\n"
    "  So reparierst du es: Repariere den Code, nicht den Test. Ist der Test selbst falsch,\n"
    "  höre auf und frage den Menschen."
)


def ohne_kommentar(zeile: str) -> str:
    return zeile.split("#", 1)[0]


def pruefe_datei(pfad: Path) -> list[str]:
    try:
        relativ = pfad.resolve().relative_to(PROJEKT).as_posix()
    except ValueError:
        return []  # Datei liegt nicht im Projekt
    if not relativ.endswith(".py") or not pfad.exists():
        return []
    fehler = []
    for nummer, zeile in enumerate(pfad.read_text(encoding="utf-8").splitlines(), start=1):
        code = ohne_kommentar(zeile)
        if relativ.startswith("kasse/") and (KOMMAZAHL.search(code) or "float(" in code):
            fehler.append(f"{relativ}:{nummer}: {zeile.strip()}\n{HILFE_GELD}")
        if relativ.startswith("tests/") and ABSCHALTEN.search(code):
            fehler.append(f"{relativ}:{nummer}: {zeile.strip()}\n{HILFE_TESTS}")
    return fehler


def alle_dateien() -> list[Path]:
    return sorted([*PROJEKT.glob("kasse/**/*.py"), *PROJEKT.glob("tests/**/*.py")])


def main() -> int:
    if "--hook" in sys.argv:
        daten = json.load(sys.stdin)
        datei = (daten.get("tool_input") or {}).get("file_path", "")
        fehler = pruefe_datei(Path(datei)) if datei else []
        if fehler:
            print("\n\n".join(fehler), file=sys.stderr)
            return 2  # Exit-Code 2: Claude Code zeigt stderr dem Agenten
        return 0
    fehler = [f for pfad in alle_dateien() for f in pruefe_datei(pfad)]
    for f in fehler:
        print(f + "\n")
    print(f"{len(fehler)} Regelverstoß/-verstöße gefunden." if fehler else "Alle Regeln eingehalten.")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
