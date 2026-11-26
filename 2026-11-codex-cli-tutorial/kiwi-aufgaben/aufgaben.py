"""kiwi-aufgaben: eine kleine Aufgabenliste für das Terminal.

    python aufgaben.py neu "Milch kaufen"
    python aufgaben.py liste
    python aufgaben.py erledigt 1
"""
import json
import sys
from pathlib import Path

DATEI = Path("aufgaben.json")


def laden():
    return json.loads(DATEI.read_text(encoding="utf-8")) if DATEI.exists() else []


def speichern(aufgaben):
    DATEI.write_text(json.dumps(aufgaben, ensure_ascii=False, indent=2), encoding="utf-8")


def hinzufuegen(aufgaben, text):
    aufgaben.append({"text": text, "fertig": False})


def erledigt(aufgaben, nummer):
    if not 1 <= nummer <= len(aufgaben):
        raise ValueError(f"Aufgabe {nummer} gibt es nicht.")
    aufgaben[nummer - 1]["fertig"] = True


def main():
    aufgaben = laden()
    befehl = sys.argv[1] if len(sys.argv) > 1 else "liste"
    if befehl == "neu":
        hinzufuegen(aufgaben, " ".join(sys.argv[2:]))
    elif befehl == "liste":
        for i, a in enumerate(aufgaben, 1):
            print(f"{i}. [{'x' if a['fertig'] else ' '}] {a['text']}")
    elif befehl == "erledigt":
        try:
            erledigt(aufgaben, int(sys.argv[2]))
        except ValueError as fehler:
            print(fehler)
            return
    else:
        print("Befehle: neu, liste, erledigt")
    speichern(aufgaben)


if __name__ == "__main__":
    main()
