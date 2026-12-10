# Claude Code Tutorial Deutsch für Anfänger: Deine erste Website

Material zum Video vom KIwi-Kanal (Dezember 2026). Wir bauen mit Claude Code die Website für ein **fiktives Café „Café Kiwi“** –
vom leeren Ordner bis online, ohne selbst zu programmieren.

- `cafe-kiwi/` – die fertige Beispiel-Website (nur HTML, CSS, JavaScript; keine Bibliotheken). Öffne `index.html` per Doppelklick
  im Browser oder ziehe den Ordner auf [Netlify Drop](https://app.netlify.com/drop).
- `cafe-kiwi/CLAUDE.md` – der Notizzettel mit unseren Regeln für Claude Code.
- [`SPICKZETTEL.md`](SPICKZETTEL.md) – alle Befehle und Tasten aus dem Video auf einer Seite.

Adresse, Telefonnummer und E-Mail auf der Seite sind erfunden. Die Bildschirme im Video sind nach der offiziellen Doku nachgebaut;
die Seite hier ist eine Beispiel-Umsetzung der Aufträge aus dem Video – Claude Code baut bei dir nie Zeile für Zeile dasselbe.

## Die Aufträge aus dem Video

1. **Grundgerüst**
   > Erstelle eine einfache Website für mein Café namens Café Kiwi, mit Speisekarte, Öffnungszeiten und Kontakt.

2. **Aussehen – mit dem Prompt-Baukasten** (vorher mit `Shift + Tab` in den plan mode)
   > **Ziel:** Gäste aus der Nachbarschaft sollen die Speisekarte sehen und einen Tisch reservieren.
   > **Inhalt:** Startseite mit dem Namen, Speisekarte mit Preisen, Öffnungszeiten, Kontakt.
   > **Stil:** warm und gemütlich, helle Farben, viel Platz, große Bilder, freundliche Schrift.
   > **Prüfen:** Muss auf dem Handy genauso gut funktionieren. Kein Text läuft über den Rand.

3. **Notizzettel:** `/init`, danach die Regeln aus `cafe-kiwi/CLAUDE.md` ergänzen.

4. **Handyansicht** (Screenshot mit `Alt + V` einfügen)
   > Auf dem Handy rutscht das Menü übereinander. Bitte mach daraus ein Menü zum Aufklappen.

5. **Eigene Fotos**
   > Nimm die Fotos aus dem Ordner bilder für die Speisekarte.

6. **Reservieren per Telefon**
   > Der Knopf „Tisch reservieren“ soll auf dem Handy direkt die Telefonnummer wählen.

7. **Der typische Fehler** (unklar – nicht nachmachen 😉)
   > mach die Farben moderner

   → `Esc` stoppt, `Esc Esc` oder `/rewind` → **Restore code** spult zurück.

8. **Der bessere Auftrag**
   > Mach die Farben etwas frischer, aber behalte Creme und Grün. Ändere nur die Knöpfe und die Überschriften. Der Text muss gut lesbar bleiben.

## Quellen (gelesen am 10.12.2026)

- Claude Code Quickstart, Setup, Permission modes, Checkpointing, Interactive mode, Memory, Best practices: https://code.claude.com/docs
- Preise und Pläne: https://claude.com/pricing
- Netlify Drop: https://docs.netlify.com/start/quickstarts/netlify-drop-quickstart/
- GitHub Pages: https://docs.github.com/en/pages/quickstart · Cloudflare Pages: https://developers.cloudflare.com/pages/get-started/direct-upload/
