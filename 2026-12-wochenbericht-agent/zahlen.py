"""Rechnet die Zahlen der Woche aus. Das macht der Code, nicht das Sprachmodell."""
import csv
import sys
from pathlib import Path


def lade_aufgaben(pfad="woche/aufgaben.csv"):
    with Path(pfad).open(encoding="utf-8", newline="") as datei:
        return list(csv.DictReader(datei, delimiter=";"))


def kopfzeile(aufgaben):
    anzahl = {s: sum(a["status"] == s for a in aufgaben) for s in ("fertig", "blockiert", "offen")}
    stunden = sum(float(a["stunden"].replace(",", ".")) for a in aufgaben)
    return (f"Fertig: {anzahl['fertig']} von {len(aufgaben)} | Blockiert: {anzahl['blockiert']} | "
            f"Offen: {anzahl['offen']} | Stunden: " + f"{stunden:g}".replace(".", ","))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(kopfzeile(lade_aufgaben()))
