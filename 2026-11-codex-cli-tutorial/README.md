# Codex CLI Tutorial Deutsch – Beispielprojekt

Begleitmaterial zum YouTube-Video **„Codex Tutorial Deutsch: Codex CLI installieren & richtig nutzen (GPT-6.2 Sol)“**.

## Inhalt

| Datei | Wofür |
|---|---|
| `kiwi-aufgaben/aufgaben.py` | Kleine Aufgabenliste für das Terminal (`neu`, `liste`, `erledigt`) – Stand nach dem Video |
| `kiwi-aufgaben/test_aufgaben.py` | Drei Tests (pytest), inklusive Test für eine Nummer, die es nicht gibt |
| `kiwi-aufgaben/AGENTS.md` | Regeln für Codex: Aufbau, Tests starten, „Antworte auf Deutsch“ |
| `config.toml` | Beispiel für `~/.codex/config.toml`: Modell, Denkstufe, Netzwerk (auskommentiert) |

## Installation von Codex CLI (offizielle Befehle, Stand 26.11.2026)

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

macOS und Linux:

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

Alternativ: `npm install -g @openai/codex` oder `brew install --cask codex`. Danach: `codex --version`, dann im Projektordner `codex`.

## Beispiel ausprobieren

```bash
cd kiwi-aufgaben
python aufgaben.py neu "Milch kaufen"
python aufgaben.py liste
python aufgaben.py erledigt 1
python -m pip install pytest
python -m pytest
```

## Die Aufgabe aus dem Video

> Füge einen Befehl „erledigt“ hinzu, der eine Aufgabe als fertig markiert, und schreib einen Test dafür.

Danach mit `/diff` und `/review` prüfen und erst dann selbst mit Git committen.

Quellen: github.com/openai/codex (README, Releases), learn.chatgpt.com/docs/codex (CLI, Konfiguration, AGENTS.md, Befehle).
