# Installation und Befehle

## Ollama installieren

| System | So geht's | Voraussetzung |
|---|---|---|
| Windows | `OllamaSetup.exe` von https://ollama.com/download starten (keine Administratorrechte nötig) – oder in PowerShell: `irm https://ollama.com/install.ps1 \| iex` | Windows 10 22H2 oder neuer |
| macOS | `ollama.dmg` öffnen, App in den Ordner „Programme“ ziehen | macOS 14 (Sonoma) oder neuer; Apple M: CPU + GPU, Intel: nur CPU |
| Linux | `curl -fsSL https://ollama.com/install.sh \| sh` | – |

Platz: Ollama selbst rund 4 GB, Modelle zusätzlich (oft 10–20 GB pro Stück). Update unter Linux mit demselben Befehl.

## Erster Start (App)

Ollama-App öffnen → „Sign in“ (nur für Cloud-Modelle) **oder** ein lokales Modell wählen → Modell lädt einmal herunter →
Chatfenster. Für echte lokale KI brauchst du kein Konto.

## Terminal

```bash
ollama run gemma4:e2b      # lädt das Modell (falls nötig) und startet den Chat, /bye beendet
ollama pull gemma4:12b     # nur herunterladen
ollama ls                  # alle Modelle auf dem Rechner
ollama ps                  # gerade geladene Modelle (Spalten PROCESSOR, CONTEXT)
ollama stop gemma4:12b     # sofort aus dem Speicher entladen (sonst nach 5 Minuten)
ollama rm gemma4:12b       # von der Festplatte löschen
```

`ollama ps` → Spalte **PROCESSOR**: `100% GPU` ideal · `100% CPU` = im Arbeitsspeicher (langsam) · `48%/52% CPU/GPU` = aufgeteilt.

## LM Studio

- Mac mit Apple-Chip (M1–M4), macOS 14+ · Windows x64 mit AVX2 oder ARM · Linux (AppImage, Ubuntu 20.04+); 16 GB RAM empfohlen
- Reiter **Discover** (Strg + 2 / ⌘ + 2) → Modell suchen → Variante wählen (Q4 kleiner, Q8 genauer) → Download
- Reiter **Chat** → oben **Model Loader** → Modell laden → chatten (neuer Chat: Strg + N / ⌘ + N)
- Dokument in den Chat ziehen: bleibt laut LM Studio auf deinem Rechner; Internet nur für Suche und Download

## Fünf Ideen (aus der Ollama-CLI-Doku)

```bash
ollama run gemma4 "Was ist auf diesem Bild? ./urlaub.jpg"            # Bild beschreiben
ollama run nimble --ask "Wird hier eine Erstattung verlangt?" < ticket.txt   # Ja/Nein-Entscheidung
ollama run nimble --ask "Welches Team?" \
  --choice rechnung="Zahlungen" --choice technik="Software" < ticket.txt    # eigene Kategorien
ollama run phonon "Hello from Ollama."                                 # Text vorlesen
ollama run phonon "Hello from Ollama." > speech.wav                    # als WAV-Datei speichern
```

Dazu: Fragen zu Dokumenten (LM Studio) und Programmieren mit Hilfe (VS Code, siehe `einstellungen.md`).
