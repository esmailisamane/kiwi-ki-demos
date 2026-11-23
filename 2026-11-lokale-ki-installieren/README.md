# Lokale KI installieren: Alles für Anfänger (Ollama & LM Studio)

Begleitmaterial zum Video **„Lokale KI installieren“** vom Kanal KIwi – KI einfach erklärt.

> **Hinweis:** Alle Befehle, Einstellungen und Modellgrößen stammen aus der offiziellen Doku von Ollama
> (github.com/ollama/ollama/docs), der Ollama-Modellbibliothek (ollama.com/library) und der Doku von LM Studio
> (lmstudio.ai/docs), Stand 22.11.2026. Die Bildschirme im Video sind danach nachgebaut. Kein offizielles Video von
> Ollama oder LM Studio.

## Inhalt

- [`modelltabelle.md`](modelltabelle.md) – welches Modell zu welchem PC passt (mit Downloadgrößen)
- [`befehle.md`](befehle.md) – Installation je System und alle Befehle aus dem Video
- [`einstellungen.md`](einstellungen.md) – Kontext, Nur-lokal-Modus, Speicherort der Modelle, VS Code

## Die Faustregel in einem Satz

Die Modelldatei muss in deinen **Grafikspeicher (VRAM)** passen – beim Mac mit Apple-Chip in den gemeinsamen Speicher –
plus etwas Luft. Laut Ollama-Doku: für ein Modell mit rund 7,2 GB sind 8 GB freier Grafikspeicher empfohlen. Passt es nicht,
weicht Ollama auf den Arbeitsspeicher aus: es läuft, aber langsamer.

## Typische Fehler

| Problem | Ursache | Lösung |
|---|---|---|
| Antworten quälend langsam | `ollama ps` zeigt `100% CPU` – Modell liegt im Arbeitsspeicher | eine Stufe kleiner in der Modelltabelle |
| `48%/52% CPU/GPU` | Modell zu groß für den Grafikspeicher, wurde aufgeteilt | kleineres Modell |
| Modell vergisst den Anfang langer Texte | Kontext zu klein (unter 24 GiB VRAM Standard 4k) | Ollama-App → Settings → Context length höher, Speicher im Blick |
| Modell läuft gar nicht lokal | Name endet auf `-cloud` / `:cloud` | nur Namen ohne `cloud` nehmen |
| Keine Modelle in VS Code | Ollama läuft nicht / kein Modell | `ollama ls`, dann „Ollama: Refresh Models“, sonst „Ollama: Diagnose Models“ |

## Quellen

- Ollama Quickstart, CLI, FAQ, Windows/macOS/Linux, Kontextlänge, VS Code: https://github.com/ollama/ollama/tree/main/docs
- Ollama-Modellbibliothek: https://ollama.com/library
- LM Studio Doku (Systemanforderungen, Modelle laden, Offline): https://lmstudio.ai/docs
