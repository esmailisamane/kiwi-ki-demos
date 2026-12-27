# KIwi – KI-Demos

Code und echte Ergebnisse zu den **KI-News** und Einzelvideos vom YouTube-Kanal **KIwi – KI einfach erklärt**
(praktische KI für Entwickler).

Zu jedem Video gibt es einen eigenen Ordner mit einem kleinen, echten Experiment – kein reines Nacherzählen von News:

- der Code aus dem Video zum Selbst-Ausprobieren,
- `outputs/` mit den echten Ausgaben der Läufe, die im Video zu sehen sind,
- ein README mit Version, Datum und Quellen.

Alles läuft lokal; wo ein Modell nötig ist, steht es im jeweiligen README. Werkzeuge und Modelle ändern sich schnell –
prüfe immer die Version, mit der getestet wurde. Modellverhalten ist nicht vollständig deterministisch.

## Videos

| Datum | Thema | Ordner |
|---|---|---|
| 27.12.2026 | MCP Server Tutorial Deutsch: KI Agent mit Python und Claude Code – der Vertrags-Wächter nennt Kündigungsfristen und schreibt Entwürfe: MCP 2026-07-28, Leserechte, Schutz vor Prompt Injection, 20 Evals, Tracing (mit Tests) | [2026-12-vertrags-waechter](2026-12-vertrags-waechter) |
| 26.12.2026 | KI Agenten erstellen mit Claude: Tutorial Deutsch für Anfänger – Wochenbericht-Agent für Claude Code mit CLAUDE.md, zwei Python-Programmen (rechnen und prüfen), Skill und Rechten; Quelle hinter jedem Satz, 7 Tests, Studien als Hintergrund | [2026-12-wochenbericht-agent](2026-12-wochenbericht-agent) |
| 25.12.2026 | AI System Design Tutorial Deutsch: LLM, RAG, AI Agents – kleiner Shop-Assistent in Python (ohne API-Schlüssel, Modelle als Platzhalter) mit Guardrails, Router, Cache, Freigabe, Gateway mit Fallback und Trace; der Cache-Fehler und seine Korrektur, 6 Tests, Checkliste, alle Quellen | [2026-12-ai-system-design](2026-12-ai-system-design) |
| 22.12.2026 | Spec-Driven Development erklärt: Erst die Spec, dann schreibt die KI den Code – Beispielprojekt „Werkzeugverleih“ mit Verfassung, spec.md (WENN … DANN MUSS DAS SYSTEM …), plan.md, tasks.md, Code und 6 Tests; der echte Fehler am Rückgabetag und seine Korrektur; Spec Kit, Kiro, OpenSpec, alle Quellen | [2026-12-spec-driven-development](2026-12-spec-driven-development) |
| 18.12.2026 | Harness Engineering Tutorial Deutsch: KI-Agenten, die Fehler nicht wiederholen – Beispielprojekt „Vereinskasse“ mit AGENTS.md (Wegweiser), eigenem Prüfskript mit Reparatur-Meldungen und zwei Claude-Code-Hooks (PostToolUse + Stop), echte Ausgaben, alle Quellen | [2026-12-harness-engineering](2026-12-harness-engineering) |
| 15.12.2026 | Riemann-Hypothese gelöst? Was die KI wirklich bewiesen hat – Python-Programm ohne Zusatzpakete: Primzahlen zählen vs. Li(x), die ersten zehn Nullstellen der Zeta-Funktion auf der Linie ½, Gegenprobe daneben, plus der echte Rechenfehler und seine Korrektur; alle Quellen | [2026-12-riemann-hypothese-ki](2026-12-riemann-hypothese-ki) |
| 10.12.2026 | Claude Code Tutorial Deutsch für Anfänger: Deine erste Website – fertige Beispielseite „Café Kiwi“ (HTML, CSS, JavaScript, Handymenü), alle Aufträge mit Prompt-Baukasten, CLAUDE.md und Spickzettel; online mit Netlify Drop (nach offizieller Doku nachgebautes Tutorial) | [2026-12-claude-code-website](2026-12-claude-code-website) |
| 07.12.2026 | Claude Code kostenlos mit Ollama: Qwen 4 lokal einrichten – Ampel (36 GB), Kontext 64k, ollama launch claude, :cloud-Falle | [2026-12-claude-code-ollama-qwen4](2026-12-claude-code-ollama-qwen4) |
| 01.12.2026 | Subagents vs Agent Teams erklärt: Multi-Agenten-Systeme in Claude Code – Beispiel-Subagent `code-reviewer` (nur lesen), `settings.json` zum Einschalten der Agent Teams und Entscheidungshilfe mit drei Fragen (Erklärvideo nach offizieller Doku) | [2026-12-subagents-agent-teams](2026-12-subagents-agent-teams) |
| 26.11.2026 | Codex Tutorial Deutsch: Codex CLI installieren & richtig nutzen (GPT-6.2 Sol) – Beispielprojekt kiwi-aufgaben mit Tests, AGENTS.md und config.toml, alle Installationsbefehle | [2026-11-codex-cli-tutorial](2026-11-codex-cli-tutorial) |
| 24.11.2026 | KI ausgebrochen erklärt: So entkommen KI-Agenten aus der Sandbox – Checkliste mit sieben Regeln für deinen eigenen Agenten, Patch-Stand der Coding-Tools und alle Quellen zu OpenAI, Hugging Face und der Klage aus Kalifornien (Erklärvideo, keine Angriffsanleitung) | [2026-11-ki-ausgebrochen-erklaert](2026-11-ki-ausgebrochen-erklaert) |
| 22.11.2026 | Lokale KI installieren: Alles für Anfänger (Ollama & LM Studio) – Spickzettel mit Modelltabelle für 8/16/32 GB, allen Befehlen, typischen Fehlern (`ollama ps`), Nur-lokal-Modus, Kontext und VS Code (nach offizieller Doku nachgebautes Tutorial) | [2026-11-lokale-ki-installieren](2026-11-lokale-ki-installieren) |
| 19.11.2026 | Hermes Agent Deutsch: Installieren & einrichten – lokal mit Ollama – Checkliste (Ollama, Modell mit Tool Calling, Kontext 64K, `ollama launch hermes`, Memory, Skills, Telegram, Sicherheit) und vorsichtige Beispiel-Konfiguration (nach offizieller Doku nachgebautes Tutorial) | [2026-11-hermes-agent-ollama](2026-11-hermes-agent-ollama) |
| 18.11.2026 | Claude Code Docker Sandbox: Agenten sicher laufen lassen – Checkliste mit allen `sbx`-Befehlen (Installation je System, Netzwerk-Regeln, Secrets, Clone-Modus) und Beispielprojekt „kiwi-kurse“ (nachgestelltes Tutorial nach offizieller Doku, nicht ausgeführt) | [2026-11-claude-code-docker-sandbox](2026-11-claude-code-docker-sandbox) |
| 15.11.2026 | Claude Code Design: `/design` Schritt für Schritt – Brief-Vorlage, Checkliste mit allen Befehlen und dem Umzug von claude.ai/design vor dem 14.12., Beispiel-App „Kiwi Rezepte“ im Startzustand (nachgestelltes Tutorial nach offizieller Doku) | [2026-11-claude-code-design](2026-11-claude-code-design) |
| 08.11.2026 | KI-Agent erstellen mit Python: Rechnungs-Agent mit dem Claude Agent SDK – eigene Werkzeuge, Freigabe per `can_use_tool`, Regel gegen das Raten, Notbremsen (mit Offline-Tests und erfundenen Beispiel-Rechnungen; nachgestelltes Tutorial, nicht gegen die API ausgeführt) | [2026-11-rechnungs-agent](2026-11-rechnungs-agent) |
| 07.11.2026 | DeepSeek Harness Deutsch: Installation, Modi & eigenes Plugin – Plugin `commit_message` (TypeScript + Bundle) und Checkliste, nach offizieller Doku (nachgestelltes Tutorial, nicht ausgeführt) | [2026-11-deepseek-harness-plugin](2026-11-deepseek-harness-plugin) |
| 02.11.2026 | Agent Harness erklärt: Mini-Harness in Python mit lokalem llama3.2 (Werkzeug, Schleife, Freigabe, Gedächtnis, Grenzen) – 0/10 gegen 10/10 nur durch Kontext, plus Claude Codes echte Schleife per stream-json (mit Tests) | [2026-11-agent-harness](2026-11-agent-harness) |
| 01.11.2026 | Claude Code Skills: eigener Skill „commit-check“ (Geheimnisse vor dem Commit finden), description gut/schwach/breit in 54 echten Läufen, YAML-Falle und Git-Hook (mit Skill zum Kopieren) | [2026-11-claude-code-skills](2026-11-claude-code-skills) |
| 28.10.2026 | OpenCode 2 + Ollama: lokal und kostenlos coden – drei Einstellungen (Kontext, Zeitgrenze, Instruct-Modell) und eine Rechte-Liste (mit opencode.json und Modelfile) | [2026-10-opencode-ollama](2026-10-opencode-ollama) |
| 24.10.2026 | MCP Server erstellen mit Python & FastMCP: eigener Mock-Server mit SQLite, Regeln in vier Schichten, Elicitation und 25 Claude-Code-Läufen (mit Tests) | [2026-10-fastmcp-mock-server](2026-10-fastmcp-mock-server) |
| 22.10.2026 | Claude Code Limits: Was frisst dein Pro-Limit? 18 Läufe mit Opus, Sonnet, Haiku, Effort, CLAUDE.md und Resume (mit Mess-Skript) | [2026-10-claude-code-limits](2026-10-claude-code-limits) |
| 18.10.2026 | Claude Code Hooks: .env schützen – Deny-Regel gegen PreToolUse-Hook, 7 Wege im echten Test (mit Hook-Skript und Offline-Test) | [2026-10-claude-code-hooks-env](2026-10-claude-code-hooks-env) |
| 16.10.2026 | Claude Code Remote Control: Push aufs Handy, Freigabe vom Handy und Notification Hook unter Windows im Test (mit Hook-Skript und Messwerten) | [2026-10-claude-code-remote-control](2026-10-claude-code-remote-control) |
| 14.10.2026 | MCP Server in Claude Code: 37 Werkzeuge, +522 gegen +8.113 Tokens, und eine manipulierte Werkzeug-Beschreibung im Test | [2026-10-mcp-server-claude-code](2026-10-mcp-server-claude-code) |
| 13.10.2026 | Claude Code Agents: Subagents mit Haiku 5.5, 36 versteckte Fehler, fünf Teams im Vergleich (mit Test-Shop und allen Läufen) | [2026-10-claude-code-agents-haiku](2026-10-claude-code-agents-haiku) |
| 09.10.2026 | Gemini kostenlos ab 9. Oktober: drei Aufgaben, drei Gratis-KIs + Pro gratis in AI Studio (mit lokalem Test-Skript) | [2026-10-gemini-kostenlos-test](2026-10-gemini-kostenlos-test) |
| 03.10.2026 | Claude Code Mods: eigener Wächter-Mod gegen Force-Push (mit echtem Test) | [2026-10-claude-code-mods](2026-10-claude-code-mods) |

## Kurse

- **AI Security in der Praxis – KI-Anwendungen sicher bauen**: https://github.com/esmailisamane/ai-security-in-der-praxis

## Lizenz

MIT – siehe [LICENSE](LICENSE).
