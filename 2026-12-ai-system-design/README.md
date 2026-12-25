# AI System Design Tutorial Deutsch: LLM, RAG, AI Agents

Beispielcode zum Video vom Kanal **KIwi – KI einfach erklärt** (Dezember 2026): ein kleiner Shop-Assistent, der zeigt,
welche Bausteine um ein Sprachmodell herum nötig sind.

```
Frage -> Eingang -> Router -> Cache / Suche / Bestellung -> Freigabe -> Gateway (Fallback) -> Ausgang -> Antwort
         ................................ Trace ................................
```

**Wichtig:** Die Modelle sind einfache Platzhalter-Funktionen, es läuft kein echtes LLM. Suche und Router arbeiten mit
Stichworten. So kannst du die Architektur ohne API-Schlüssel nachlesen. Für den echten Einsatz ist der Code nicht gedacht.

## Ausprobieren

Voraussetzung: Python 3.9 oder neuer, keine Zusatzpakete.

```
python demo.py                # eine Anfrage auf ihrem ganzen Weg, Cache-Treffer, Fallback
python cache_fehler.py        # der Fehler aus dem Video: Tom sieht Lenas Bestellung
python -m unittest -v         # 6 kleine Evals
```

Unsere Ausgaben liegen in `outputs/`. Ein echtes Modell schließt du an, indem du `kleines_modell` und `grosses_modell`
in `shopbot.py` ersetzt und bei einem Ausfall `ModellFehler` auslöst.

## Checkliste: Welchen Baustein brauchst du?

| Frage | Baustein |
|---|---|
| Fehlt dem Modell Wissen aus deinen Texten? | RAG |
| Braucht es aktuelle Daten? | Tools |
| Gibt es persönliche oder heikle Inhalte? | Guardrails |
| Sind die Anfragen sehr verschieden? | Router |
| Darf der Dienst nicht ausfallen? | Gateway mit Fallback |
| Wiederholen sich viele Fragen? | Cache (nie für Persönliches) |
| Verändert die KI etwas? | Wenig Rechte + Freigabe durch Menschen |
| Immer, von Anfang an | Trace + Evals |

## Quellen

- Chip Huyen: https://huyenchip.com/2024/07/25/genai-platform.html
- Anthropic: https://www.anthropic.com/engineering/building-effective-agents
- Anthropic: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- OWASP Excessive Agency: https://genai.owasp.org/llmrisk/llm062025-excessive-agency/
