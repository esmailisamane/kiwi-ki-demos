"""Vergleicht einen Bericht mit den Quellen. Exit-Code 1, wenn etwas nicht stimmt."""
import re
import sys
from pathlib import Path

from zahlen import kopfzeile, lade_aufgaben

ABSCHNITTE = {"## Fertig": "fertig", "## Blockiert": "blockiert", "## Offen": "offen"}


def pruefe(bericht, aufgaben, notizen):
    fehler = []
    status = {a["id"]: a["status"] for a in aufgaben}
    quellen = set(status) | set(re.findall(r"\bN\d+\b", notizen))
    soll = kopfzeile(aufgaben)
    if soll not in bericht.splitlines():
        fehler.append(f"Kopfzeile falsch. Richtig ist: {soll}")
    abschnitt, genannt = None, set()
    for zeile in bericht.splitlines():
        if zeile.startswith("## "):
            abschnitt = ABSCHNITTE.get(zeile.strip())
        if not zeile.startswith("- "):
            continue
        belege = re.findall(r"\[([AN]\d+)\]", zeile)
        if not belege:
            fehler.append(f"Ohne Quelle: {zeile}")
        for beleg in belege:
            if beleg not in quellen:
                fehler.append(f"Quelle {beleg} gibt es nicht")
            elif beleg in status and abschnitt:
                genannt.add(beleg)
                if status[beleg] != abschnitt:
                    fehler.append(f"{beleg} steht unter '{abschnitt}', ist aber '{status[beleg]}'")
    fehler += [f"{i} fehlt im Bericht" for i in status if i not in genannt]
    return fehler


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pfad = sys.argv[1] if len(sys.argv) > 1 else "berichte/bericht.md"
    funde = pruefe(Path(pfad).read_text(encoding="utf-8"), lade_aufgaben(),
                   Path("woche/notizen.md").read_text(encoding="utf-8"))
    print("\n".join(f"FEHLER: {f}" for f in funde) if funde else "OK: Zahlen und Quellen stimmen")
    sys.exit(1 if funde else 0)
