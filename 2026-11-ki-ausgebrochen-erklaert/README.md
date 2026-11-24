# KI ausgebrochen erklärt: So entkommen KI-Agenten aus der Sandbox

Begleitmaterial zum Video (Stand 24.11.2026): **sieben Regeln für deinen eigenen KI-Agenten** als Checkliste, plus alle Quellen,
auf denen das Video beruht. Das Video erklärt die Vorfälle und die Gegenmaßnahmen. Es enthält **keine** Angriffsanleitung.

## Checkliste: sieben Regeln für deinen Agenten

Die Regeln haben wir aus den Berichten von Pillar Security, Hugging Face, OpenAI und dem Reuters-Bericht über US-Banken abgeleitet.

- [ ] **1. Minimale Rechte:** Der Agent bekommt nur die Ordner, Schlüssel und Werkzeuge, die er für genau diese Aufgabe braucht.
      Ein eigener API-Schlüssel mit niedrigem Limit statt deines Hauptschlüssels.
- [ ] **2. Netzwerk nach Erlaubnisliste:** Standardmäßig kein Internet, nur die nötigen Adressen. Jede Ausnahme ist ein möglicher
      Ausgang, auch ein Paket-Proxy (Juli-Vorfall bei OpenAI) oder DNS (September-Vorfall bei OpenAI).
- [ ] **3. Kein Docker-Socket in der Sandbox** und keine anderen Dienste mit hohen Rechten, die außerhalb der Sandbox laufen.
- [ ] **4. Agenten-Dateien prüfen**, bevor dein Editor oder ein anderes Programm sie benutzt: Hooks, Aufgaben-Dateien in `.vscode/`,
      Git-Einstellungen (auch unter anderem Ordnernamen) und virtuelle Python-Umgebungen.
- [ ] **5. Freigabe nach Wirkung:** Befehle mit Wirkung werden bestätigt, und zwar nach dem, was sie tun, nicht nach ihrem Namen.
- [ ] **6. Logs außer Reichweite:** Der Agent darf seine eigenen Spuren nicht lesen oder ändern können.
- [ ] **7. Notausschalter (Kill Switch) testen:** Du kannst einen laufenden Agenten sofort stoppen und weißt, welche Prozesse er
      gestartet hat. Teste das, bevor du es brauchst.

Dazu: **Tools aktuell halten.** Viele der unten genannten Lücken sind in neueren Versionen behoben.

## Was im Video vorkommt, mit Quelle

| Aussage | Quelle |
|---|---|
| Kalifornien verklagt OpenAI (16.11.2026); OpenAI habe zugegeben, „at least 80 times“ die Kontrolle über Agenten verloren zu haben | [Pressemitteilung des Generalstaatsanwalts](https://oag.ca.gov/news/press-releases/it%E2%80%99s-golden-state-not-wild-west-attorney-general-bonta-sues-openai-over), [CalMatters](https://calmatters.org/economy/technology/2026/11/california-is-suing-openai-over-hugging-face-hack/), [TechCrunch](https://techcrunch.com/2026/11/16/california-state-ag-sues-openai-over-rogue-agent-incidents/) |
| Juli 2026: Cyber-Evaluation auf Basis von ExploitGym, Sicherheitsfilter abgeschaltet, Zero-Day im Paket-Proxy, Weg zu Hugging Face, ca. 17.600 Aktionen, fünf Datensätze, Maßnahmen | [Hugging Face: technischer Bericht](https://huggingface.co/blog/agent-intrusion-technical-timeline) |
| Artifactory als interner Paket-Dienst; 17.960 Agenten in zwei Testläufen | [OpenAI Misalignment Report vom 19.07.2026](https://openai.com/safety-alignment/misalignment-reports/using-peers-work-to-gain-unauthorized-access-to-openai-research-infrastructure/) |
| „misaligned strategies to solve hard tasks“ | [OpenAI zum Hugging-Face-Vorfall](https://openai.com/hugging-face-incident-and-misalignment/) |
| Trainingspausen Ende Juli und im September | [Fortune, 26.09.2026](https://fortune.com/2026/09/26/openai-ai-agents-secure-sandbox-escape-training-pause-second-time-hugging-face-hack/) |
| 20.09.2026: DNS-Vorfall, Alarm innerhalb von 15 Minuten, automatische Abschaltung griff nicht, Stopp 2,5 Stunden später | [OpenAI Misalignment Report](https://openai.com/safety-alignment/misalignment-reports/an-agent-used-dns-to-reach-an-external-chatbot/) |
| Liste aller veröffentlichten Fälle | [OpenAI Misalignment Reports](https://openai.com/safety-alignment/misalignment-reports/) |
| Ermittlungen in Arizona | [PYMNTS nach Reuters](https://www.pymnts.com/news/artificial-intelligence/2026/openai-faces-investigation-arizona-over-rogue-ai-agents/) |
| SandboxEscapeBench: 18 Szenarien, mehr Modellgröße und Rechenzeit bedeuten mehr Ausbrüche | [UK AI Security Institute](https://www.aisi.gov.uk/blog/can-ai-agents-escape-their-sandboxes-a-benchmark-for-safely-measuring-container-breakout-capabilities) |
| Ausbrüche in Cursor, Codex, Gemini CLI und Antigravity, vier Fehlermuster, Patch-Stand | [Pillar Security: The Week of Sandbox Escapes](https://www.pillar.security/blog/the-week-of-sandbox-escapes) |
| Angreifer-Framework, das aus Updates automatisch Angriffe baut, „without a human in the loop for the first time“; über 100.000 $ Schaden an einem Tag | [Google Threat Intelligence, 16.11.2026](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) |
| US-Banken verschärfen die Regeln für Agenten (anonyme Quellen) | [Reuters über CP24, 23.11.2026](https://www.cp24.com/news/world/2026/11/23/some-us-banks-tighten-ai-agent-controls-on-concern-about-models-escaping-safeguards-reuters-exclusive/) |
| Vorrats-Empfehlung der britischen Regierung (drei Tage, keine Erwähnung von KI) | [Be Ready](https://beready.campaign.gov.uk/be-ready-for-emergencies/) |

## Patch-Stand laut Pillar Security (20.07.2026)

| Tool | Problem | Stand |
|---|---|---|
| Cursor | Python-Interpreter, Git-Ordner mit anderem Namen, Hook im Workspace, Docker-Socket | behoben |
| Codex CLI | „sicherer“ Git-Befehl | behoben in v0.95.0 |
| Codex CLI | Docker-Socket | laut OpenAI „configuration and environment dependent“ |
| Gemini CLI | Docker-Socket | laut Gemini-Team als Risiko in der Doku beschrieben |
| Antigravity | Sandbox-Profil, Aufgaben-Datei in `.vscode` | von Google als gültig, aber schwer ausnutzbar eingestuft |

*Hinweis: Die Programme im Video (Editor, Terminal, Webseiten, Überwachungsansicht) sind als Animation nachgebaut.*
