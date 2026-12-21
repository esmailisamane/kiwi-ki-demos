"""Stop-Hook: Claude darf erst "fertig" sagen, wenn alle Tests grün sind.

Claude Code startet dieses Skript, wenn der Agent aufhören will.
Exit-Code 2 = nicht aufhören; der Text auf stderr geht an Claude als Begründung.
"""

import json
import subprocess
import sys
from pathlib import Path

# Windows: sonst alte Codepage, aus "Beträge" wird "Betr�ge".
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

PROJEKT = Path(__file__).resolve().parent.parent.parent

daten = json.load(sys.stdin)

# Läuft Claude schon wegen dieses Hooks weiter? Dann nicht noch einmal blockieren –
# sonst könnte der Agent in einer endlosen Schleife landen.
if daten.get("stop_hook_active"):
    sys.exit(0)

lauf = subprocess.run(
    [sys.executable, "-m", "pytest", "-q", "-rfE", "--no-header", "-p", "no:cacheprovider"],
    cwd=PROJEKT,
    capture_output=True,
    text=True,
)
if lauf.returncode == 0:
    sys.exit(0)

# Nur die Kurzfassung weitergeben: Der Kontext des Agenten ist knapp.
zeilen = lauf.stdout.strip().splitlines()
kurz = [z for z in zeilen if z.startswith(("FAILED", "ERROR"))]
letzte_zeilen = "\n".join(kurz + zeilen[-1:])
print(
    "Du bist noch nicht fertig: Die Tests schlagen fehl.\n"
    f"{letzte_zeilen}\n"
    "Repariere den Code (nicht die Tests) und lass die Tests danach erneut laufen.",
    file=sys.stderr,
)
sys.exit(2)
