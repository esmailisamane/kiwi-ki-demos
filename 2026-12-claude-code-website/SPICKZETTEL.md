# Spickzettel: Claude Code für Anfänger – deine erste Website

Stand: 10.12.2026, nach der offiziellen Doku (code.claude.com/docs). Befehle können sich ändern – im Zweifel dort nachsehen.

| Was | Befehl / Taste |
|---|---|
| Installieren (Windows, PowerShell) | `irm https://claude.ai/install.ps1 \| iex` |
| Installieren (Windows, Eingabeaufforderung) | `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` |
| Installieren (Mac, Linux, WSL) | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Prüfen | `claude --version` · bei Problemen `claude doctor` |
| Ordner anlegen und starten | `mkdir cafe-kiwi` · `cd cafe-kiwi` · `claude` |
| Modus wechseln | `Shift + Tab` (manual → accept edits → plan; Windows notfalls `Alt + M`) |
| Guter Auftrag | **Ziel** · **Inhalt** · **Stil** · **Prüfen** (woran erkennt Claude Code, dass es fertig ist?) |
| Notizzettel anlegen | `/init` → `CLAUDE.md` · bearbeiten mit `/memory` |
| Datei zeigen | `@` tippen, mit `Tab` auswählen |
| Screenshot einfügen | Windows/WSL `Alt + V` · Mac `Ctrl + V` (iTerm2 `Cmd + V`) |
| Sofort stoppen | `Esc` |
| Zurückspulen | `Esc Esc` oder `/rewind` → **Restore code** |
| Frisch anfangen (nach zwei Fehlversuchen) | `/clear` |
| Limit ansehen | `/usage` |
| Langes Gespräch zusammenfassen | `/compact` |
| Morgen weitermachen | `claude -c` |
| Online stellen | Ordner auf **app.netlify.com/drop** ziehen (mit kostenlosem Konto ohne vorläufiges Passwort) |

**Wichtig:** Claude Code braucht mindestens den Pro-Plan (der kostenlose Plan enthält Claude Code nicht). Für echte Firmenseiten in
Deutschland: Impressum und meist Datenschutzerklärung – von einer Fachperson prüfen lassen.
