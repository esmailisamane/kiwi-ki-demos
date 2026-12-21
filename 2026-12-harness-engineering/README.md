# Harness Engineering Tutorial Deutsch: KI-Agenten, die Fehler nicht wiederholen

Beispielprojekt zum Video vom Kanal **KIwi – KI einfach erklärt** (Dezember 2026).

**Harness Engineering** heißt: Wenn ein KI-Agent einen Fehler macht, korrigierst du nicht nur die Antwort,
sondern seine Umgebung – damit er den Fehler nicht wiederholt. Dafür gibt es zwei Arten von Bausteinen:

- **Wegweiser (Guides)** wirken *vorher*: z. B. die `AGENTS.md` mit Befehlen, Regeln und einer Landkarte des Projekts.
- **Sensoren (Sensors)** wirken *danach*: z. B. Tests, eigene Prüfskripte und Hooks, die dem Agenten eine
  Fehlermeldung mit Reparaturweg zurückgeben.

## Was hier liegt

```
vereinskasse/                    kleine Python-Bibliothek (Mitgliedsbeiträge eines Sportvereins)
  AGENTS.md                      Wegweiser: Befehle, 3 Regeln, wo was steht (kurz, wie eine Landkarte)
  CLAUDE.md                      bindet AGENTS.md mit @AGENTS.md ein + Hinweis auf die Hooks
  docs/geld.md, docs/aufbau.md   Details, auf die AGENTS.md verweist
  fortschritt.md                 Übergabeprotokoll für lange Aufgaben
  werkzeuge/pruefe_regeln.py     Sensor: eigene Regeln (GELD-1: kein float für Geld, TEST-1: Tests nie abschalten),
                                 jede Meldung mit Reparaturweg
  .claude/settings.json          zwei Claude-Code-Hooks: PostToolUse (nach Edit/Write) und Stop
  .claude/hooks/tests_vor_stopp.py  Stop-Hook: erst fertig, wenn alle Tests grün sind
  kasse/, tests/                 der Code und 6 Tests mit pytest
  beispiel_fehler/beitrag_mit_float.py  die fehlerhafte Fassung (float für Geld) zum Ausprobieren
outputs/                         echte Ausgaben unserer Läufe (18.12.2026)
```

## Ausprobieren

Voraussetzung: Python 3.10+ und [uv](https://docs.astral.sh/uv/).

```
cd vereinskasse
uv run pytest -q                                # 6 passed
uv run python werkzeuge/pruefe_regeln.py        # Alle Regeln eingehalten.

# den typischen Fehler nachstellen (vorher kasse/beitrag.py sichern):
cp beispiel_fehler/beitrag_mit_float.py kasse/beitrag.py
uv run python werkzeuge/pruefe_regeln.py        # Regel GELD-1 in Zeile 10 und 11
uv run pytest -q                                # 2 failed, 4 passed
```

Die Hooks greifen, wenn du Claude Code in diesem Ordner startest (`.claude/settings.json` gehört zum Projekt).
Exit-Code 2 bedeutet: Claude Code zeigt den Text auf stderr dem Agenten. Beim Stop-Hook darf der Agent dann
nicht aufhören. `stop_hook_active` verhindert eine Endlosschleife: Der Agent bekommt genau eine zweite Runde.

## Ehrlicher Hinweis

Ausgeführt haben wir das Prüfskript, die Tests und beide Hook-Skripte mit Test-Eingaben (siehe `outputs/`).
Claude Code selbst haben wir mit diesem Harness **nicht** in Messläufen getestet – im Video zeigen wir den Ablauf so,
wie ihn die offizielle Doku beschreibt. Wie gut ein Agent damit arbeitet, hängt von Projekt und Modell ab.

Unsere eigenen Fehler beim Bauen: Unter Windows kamen die Umlaute kaputt beim Agenten an (Lösung:
`sys.stdout.reconfigure(encoding="utf-8")`), der Stop-Hook gab zuerst zu viel Text weiter, und in der ersten Fassung
von `docs/geld.md` stand eine falsche Beispielzahl – nachgerechnet und korrigiert.

## Quellen (gelesen am 18.12.2026)

- Mitchell Hashimoto: „My AI Adoption Journey“, 05.02.2026 – https://mitchellh.com/writing/my-ai-adoption-journey
- OpenAI (Ryan Lopopolo): „Harness engineering: leveraging Codex in an agent-first world“, 11.02.2026 – https://openai.com/index/harness-engineering/
- Birgitta Böckeler: „Harness engineering for coding agent users“, martinfowler.com, 02.04.2026 – https://martinfowler.com/articles/harness-engineering.html
- Anthropic: „Effective harnesses for long-running agents“, 26.11.2025 – https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Anthropic: „Harness design for long-running application development“, 24.03.2026 – https://www.anthropic.com/engineering/harness-design-long-running-apps
- Claude Code Doku: Memory (CLAUDE.md, AGENTS.md) – https://code.claude.com/docs/en/memory · Hooks – https://code.claude.com/docs/en/hooks
