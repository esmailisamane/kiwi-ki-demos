# Subagents vs Agent Teams erklärt: Multi-Agenten-Systeme in Claude Code

Material zum Video vom 01.12.2026 (Erklärvideo, Stand der offiziellen Doku vom 01.12.2026).

| Datei | Wofür |
|---|---|
| [`.claude/agents/code-reviewer.md`](.claude/agents/code-reviewer.md) | Beispiel-Subagent: Code-Reviewer, der nur lesen darf (Read, Glob, Grep) und ein kleines Modell nutzt |
| [`settings.json`](settings.json) | Agent Teams einschalten (experimentell) – der `env`-Eintrag gehört in deine `.claude/settings.json` |
| [`drei-fragen.md`](drei-fragen.md) | Entscheidungshilfe: normaler Chat, Subagent oder Agent Team – plus drei typische Fehler |

## So benutzt du den Code-Reviewer

1. Kopiere den Ordner `.claude/agents/` in dein Projekt.
2. Starte Claude Code im Projekt. Claude startet den Helfer selbst, wenn die `description` passt –
   oder du rufst ihn mit Namen („Lass den code-reviewer über api.py schauen“) bzw. mit `@agent-code-reviewer`.
3. Am einfachsten baust du eigene Helfer, indem du Claude darum bittest.

## Agent Teams

Agent Teams sind laut Doku experimentell und standardmäßig aus. Sie verbrauchen deutlich mehr Tokens als eine einzelne
Sitzung; die Doku empfiehlt, mit 3–5 Teammates zu starten.

## Quellen

- Subagents: https://code.claude.com/docs/en/sub-agents
- Agent Teams: https://code.claude.com/docs/en/agent-teams
- Anthropic, Multi-Agent-Research-System: https://www.anthropic.com/engineering/multi-agent-research-system
- Anthropic, Building multi-agent systems – when and how to use them: https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them

Werkzeuge ändern sich schnell – prüfe die aktuelle Doku.
