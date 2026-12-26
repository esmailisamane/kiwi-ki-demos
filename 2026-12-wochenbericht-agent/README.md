# KI Agenten erstellen mit Claude: der Wochenbericht-Agent

Beispielprojekt zum Video vom Kanal **KIwi – KI einfach erklärt** (Dezember 2026). Ein kleiner Agent für Claude Code
schreibt aus einer Tabelle und Notizen einen Wochenbericht. Zahlen kommen aus einem Programm, jede Aussage hat eine
Quelle, und ein zweites Programm prüft den Bericht.

**Wichtig:** Mira, die Fahrradwerkstatt und alle Daten sind erfunden. Der falsche Bericht in `beispiele/` ist absichtlich
von Hand so geschrieben, damit die Prüfung etwas findet. Er ist keine Ausgabe von Claude.

## Was liegt wo?

| Datei | Aufgabe |
|---|---|
| `woche/aufgaben.csv`, `woche/notizen.md` | die Quellen, jede Woche neu |
| `CLAUDE.md` | Kontext: nur das, was der Agent nicht selbst herausfinden kann |
| `zahlen.py` | zählt und addiert, gibt die Kopfzeile aus |
| `pruefen.py` | prüft Kopfzeile, Quellen, Abschnitte und fehlende Aufgaben |
| `.claude/skills/wochenbericht/SKILL.md` | der feste Ablauf, Aufruf mit `/wochenbericht` |
| `.claude/settings.json` | Rechte: Quellen und Prüfung sind für die Bearbeiten-Werkzeuge gesperrt |

## Ausprobieren

Ohne Claude, nur mit Python 3.9 oder neuer:

```
python zahlen.py
python pruefen.py beispiele/bericht_falsch.md      # meldet 2 Fehler
python pruefen.py beispiele/bericht_richtig.md     # OK: Zahlen und Quellen stimmen
python -m pytest                                   # braucht: pip install pytest
```

Mit Claude Code (laut Doku ein bezahltes Abo ab Pro oder ein Konto in der Claude Console): den Ordner öffnen, `claude`
starten, dem Ordner vertrauen und `/wochenbericht` eintippen. Der Bericht landet in `berichte/bericht.md`.

## Grenzen

- Die Prüfung erkennt falsche Zahlen und fehlende Quellen, aber nicht, ob ein Satz den Sinn der Quelle trifft. Lies den Bericht.
- Die Sperre gilt für die Bearbeiten-Werkzeuge, nicht für jeden denkbaren Terminal-Befehl. Lies, was du freigibst.
- Kommen fremde Texte in den Ordner, denk an Prompt Injection.

## Fünf Fragen für deinen eigenen Agenten

1. Was kann der Agent nicht wissen? (Kontext)
2. Was macht besser ein Programm? (Werkzeuge)
3. Woran erkenne ich ein falsches Ergebnis? (Prüfung)
4. Wie läuft es jedes Mal ab? (Skill)
5. Was darf er nie ändern? (Rechte)

## Quellen (Stand 26.12.2026)

- ReAct, Yao u. a. (2022): https://arxiv.org/abs/2210.03629
- Lost in the Middle, Liu u. a. (2023): https://arxiv.org/abs/2307.03172
- Context Rot, Chroma (2025, Anbieter einer Vektordatenbank): https://www.trychroma.com/research/context-rot
- Evaluating AGENTS.md, Gloaguen u. a. (2026): https://arxiv.org/abs/2602.11988
- LLMs Cannot Self-Correct Reasoning Yet, Huang u. a. (2023): https://arxiv.org/abs/2310.01798
- Specification gaming, DeepMind (2020): https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
- Claude-Code-Doku: https://code.claude.com/docs/en/quickstart