# Claude Code kostenlos mit Ollama: Qwen 4 lokal einrichten

Spickzettel zum Video vom 06.12.2026 (Stand der offiziellen Doku von Ollama und Qwen vom 06.12.2026).

## 0. Passt das Modell auf deinen PC?

`qwen4` gibt es bei Ollama nur als `qwen4:35b-a3b` – der Download ist **36 GB** groß. Grob brauchst du so viel freien Speicher
(Grafikkarte + RAM) wie die Datei, plus Platz für den Kontext.

| Ampel | Dein PC | Was tun? |
|---|---|---|
| Grün | deutlich mehr als 36 GB | `qwen4` nehmen |
| Gelb | knapp darunter | läuft, aber sehr langsam |
| Rot | normaler Laptop (8–16 GB) | kleineres Modell mit dem Etikett **tools** wählen: https://ollama.com/search?c=tools |

Alles Weitere funktioniert genauso – du tauschst nur den Modellnamen.

## 1. Ollama installieren

Siehe https://ollama.com/download (oder unser Video „Lokale KI installieren“).

## 2. Modell laden

```bash
ollama pull qwen4
```

## 3. Kontext auf mindestens 64k stellen (die größte Falle)

Ollama wählt den Kontext nach Grafikspeicher: unter 24 GB nur 4k, 24–48 GB 32k, ab 48 GB 256k.
Für Coding-Tools empfiehlt Ollama mindestens 64000 Tokens.

- **Ollama-App:** Settings → Regler *Context length* auf 64k
- **Terminal:**

```bash
# macOS / Linux
OLLAMA_CONTEXT_LENGTH=64000 ollama serve
```

```powershell
# Windows PowerShell
$env:OLLAMA_CONTEXT_LENGTH=64000; ollama serve
```

Prüfen:

```bash
ollama ps
```

Spalte `CONTEXT` = 64000. Spalte `PROCESSOR`: `100% GPU` ist ideal, ein Anteil CPU (z. B. `48%/52% CPU/GPU`) heißt: läuft, aber langsamer.

## 4. Claude Code installieren

```bash
# macOS / Linux
curl -fsSL https://claude.ai/install.sh | bash
```

```powershell
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

## 5. Starten – ein Befehl

```bash
ollama launch claude --model qwen4
```

### Oder von Hand

```bash
export ANTHROPIC_AUTH_TOKEN=ollama
export ANTHROPIC_API_KEY=""
export ANTHROPIC_BASE_URL=http://localhost:11434
claude --model qwen4
```

In Claude Code mit `/status` prüfen, wohin es verbunden ist. Eigene Claude-Einstellungen können die Variablen überschreiben.

## Achtung: `:cloud`

Modelle mit `:cloud` im Namen laufen nicht bei dir, sondern bei Ollama in der Cloud: Ollama-Konto nötig, laut Preisseite
zahlst du pro Token. Kostenlos und unbegrenzt ist nur, was auf deinem eigenen Rechner läuft.

## Was geht nicht?

Laut Ollama: Chatten und Dateien lesen/ändern klappt; die Websuche von Claude Code und einige erweiterte
Werkzeug-Einstellungen werden nicht voll unterstützt.

## Quellen

- Ollama + Claude Code: https://docs.ollama.com/integrations/claude-code
- Kontextlänge: https://docs.ollama.com/context-length
- Anthropic-Kompatibilität: https://docs.ollama.com/api/anthropic-compatibility
- Qwen 4 bei Ollama: https://ollama.com/library/qwen4
- Qwen4-35B-A3B Modellkarte: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ollama-Preise: https://ollama.com/pricing

Werkzeuge ändern sich schnell – prüfe die aktuelle Doku. Kein offizielles Material von Anthropic, Ollama oder Alibaba.
