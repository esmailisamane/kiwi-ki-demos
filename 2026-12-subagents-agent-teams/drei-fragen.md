# Subagent, Agent Team oder normaler Chat? – drei Fragen

1. **Ist die Aufgabe klein? Willst du viel hin und her schreiben?**
   → Bleib im **normalen Chat**.
2. **Liest der Agent viel, was du gar nicht sehen musst (z. B. eine lange Suche)?**
   → Nimm einen **Subagent**. Er arbeitet mit eigenem Kontext und bringt nur das Ergebnis zurück. Dein Chat bleibt sauber.
3. **Müssen sich Helfer absprechen – und arbeitet jeder an anderen Dateien?**
   → Nimm ein **Agent Team**. Aber nur dann: Jeder Teammate ist eine eigene Claude-Sitzung und kostet entsprechend Tokens.

## Drei typische Fehler

- Zu viele Agenten für eine kleine Aufgabe – das kostet nur Tokens.
- Eine unklare `description` – dann startet der Helfer nie von selbst.
- Zwei Teammates an einer Datei – sie überschreiben sich gegenseitig die Arbeit.

Faustregel nach Anthropic: Erst **ein Agent mit guten Skills**. Mehrere Agenten nur, wenn das nicht reicht.
