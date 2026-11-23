# Einstellungen

## Kontext (Arbeitsgedächtnis des Modells)

- Ollama-Standard: unter 24 GiB VRAM 4k Tokens, 24–48 GiB 32k, ab 48 GiB 256k.
- Ändern: Ollama-App → **Settings** → Regler **Context length** – oder `OLLAMA_CONTEXT_LENGTH=32000 ollama serve`.
- Mehr Kontext braucht mehr Speicher: Schritt für Schritt erhöhen und mit `ollama ps` prüfen (PROCESSOR noch GPU? CONTEXT?).

## Nur lokal: Cloud-Funktionen abschalten

```bash
OLLAMA_NO_CLOUD=1 ollama serve
```

oder in `~/.ollama/server.json`:

```json
{ "disable_ollama_cloud": true }
```

Danach Ollama neu starten. Im Protokoll steht `Ollama cloud disabled: true`.

## Modelle auf ein anderes Laufwerk

Standardordner: Windows `C:\Users\<Name>\.ollama\models`, macOS `~/.ollama/models`, Linux `/usr/share/ollama/.ollama/models`.
Umgebungsvariable `OLLAMA_MODELS` auf den neuen Ordner setzen (Windows: Einstellungen → „Umgebungsvariablen für dieses Konto
bearbeiten“), dann Ollama neu starten.

## VS Code

1. VS Code 1.127 oder neuer, Ollama läuft, mindestens ein Modell (`ollama ls`).
2. Erweiterung **Ollama** aus dem Marketplace installieren.
3. Chat öffnen → Modellauswahl unten im Eingabefeld → Abschnitt **Ollama**.
4. Für lokale Modelle rät die Ollama-Doku: Kontext in den Settings auf mindestens 64k, danach das VS-Code-Fenster neu laden.
5. Keine Modelle? Befehlspalette → „Ollama: Refresh Models“, sonst „Ollama: Diagnose Models“.

## Für Entwickler

Ollama ist OpenAI-kompatibel unter `http://localhost:11434/v1` (z. B. `/v1/chat/completions`). Programme mit
OpenAI-Client lassen sich oft einfach auf diese Adresse umstellen.
