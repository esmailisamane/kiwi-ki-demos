# Welches Modell passt zu deinem PC?

Downloadgrößen aus der Ollama-Bibliothek (ollama.com/library), Stand 22.11.2026. Die Gruppen sind eine Faustregel nach der
Ollama-Doku (Modelldatei + etwas Luft muss in den Grafikspeicher passen).

| Gruppe | Dein Rechner | Modelle (Ollama-Name · Download) |
|---|---|---|
| 1 | kein oder wenig Grafikspeicher, z. B. älterer Laptop mit 8 GB RAM | `lfm3:1.7b` · 1,1 GB — `gemma4:e2b` (mit Geduld; Ollama empfiehlt dafür 8 GB VRAM) |
| 2 | 8–12 GB Grafikspeicher oder Mac mit 16 GB | `gemma4:e4b` · ≈ 7 GB — `gemma4:12b` · ≈ 8 GB |
| 3 | 24 GB+ Grafikspeicher oder Mac mit 32 GB und mehr | `gpt-oss:20b` · 14 GB — `qwen3.8:27b` · 18 GB — `gemma4:31b` · 20 GB |

## So prüfst du deinen Speicher

- **Windows:** Task-Manager → Leistung → GPU → „Dedizierter GPU-Speicher“ (VRAM); „Arbeitsspeicher“ = RAM
- **Mac:** Apple-Menü → Über diesen Mac → Chip und Speicher
- **Linux:** `free -h` (Arbeitsspeicher), bei NVIDIA `nvidia-smi` (Grafikspeicher)

## Zwei Begriffe

- **b** = billion = Milliarden Parameter. Mehr Parameter: meist klüger, aber größer.
- **Quantisierung** = die Modelldatei wird komprimiert (kleiner, etwas weniger Qualität). Beispiel `gemma4:e4b`:
  bf16 16 GB · q8_0 9,0 GB · q4_K_M 6,6 GB. LM Studio empfiehlt 4 Bit oder mehr.
