# Spec-Driven Development erklärt: Erst die Spec, dann schreibt die KI den Code

Beispielprojekt zum Video vom Kanal **KIwi – KI einfach erklärt** (Dezember 2026).

**Spec-Driven Development (SDD)** heißt: Bevor dein KI-Agent Code schreibt, schreibst du (oft zusammen mit der KI) eine kurze
**Spec** – was die Software tun soll, in normaler Sprache. Daraus entstehen ein **Plan** (welche Technik) und kleine **Aufgaben**.
Erst dann schreibt der Agent den Code, und jedes Beispiel aus der Spec wird eine automatische Prüfung.

## Was hier liegt

```
werkzeugverleih/                         kleines Python-Projekt: Werkzeugverleih eines Repair-Cafés
  .specify/memory/constitution.md        die „Verfassung“: 5 Grundregeln für jede Funktion
  specs/001-ausleihe-mit-frist/
    spec.md                              Ziel, Nutzer, Anforderungen A1–A5 (WENN … DANN MUSS DAS SYSTEM …),
                                         Akzeptanzkriterien, geklärte Frage, was NICHT dazugehört
    plan.md                              Technik und Aufbau (erst hier geht es um Python)
    tasks.md                             7 kleine Aufgaben, [P] = parallel möglich
  verleih/ausleihe.py                    der Code (nur Standardbibliothek)
  tests/test_ausleihe.py                 6 Tests – ein Test je Akzeptanzkriterium
outputs/                                 echte Ausgaben unserer zwei Testläufe (22.12.2026)
```

Die Ordner sind so aufgebaut, wie GitHub Spec Kit sie anlegt (`.specify/memory/` für die Verfassung, `specs/<nummer>-<name>/`
für jede Funktion). Du brauchst Spec Kit aber nicht, um das Beispiel zu lesen oder die Tests zu starten.

## Ausprobieren

Voraussetzung: Python 3.9 oder neuer. Keine Zusatzpakete.

```
cd werkzeugverleih
python -m unittest -v          # Ran 6 tests ... OK
```

## Der echte Fehler aus dem Video

Unser erster Entwurf von `ueberfaellige()` hatte `heute >= a.rueckgabe_bis`. Dann wäre eine Ausleihe schon **am**
Rückgabetag überfällig. Die Spec sagt aber (A4): Am Rückgabedatum selbst ist sie noch pünktlich.
Der Test aus dem Akzeptanzkriterium „Am 15. März: nicht überfällig“ wurde rot (`outputs/01_erster_entwurf_test.txt`).
Korrektur: `>` statt `>=` – danach alle 6 Tests grün (`outputs/02_nach_der_korrektur_test.txt`).

## Werkzeuge für SDD (Stand 22.12.2026)

- **GitHub Spec Kit** (MIT): `uv tool install specify-cli`, dann `specify init <projekt> --integration <agent>`.
  Im Chat des Agenten: `/speckit-constitution`, `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement`,
  `/speckit-converge`. Braucht Python 3.11+, uv; unter Windows PowerShell 7+.
- **Kiro** (Amazon): eigene Entwicklungsumgebung mit `requirements.md` (EARS: WHEN … THE SYSTEM SHALL …), `design.md`, `tasks.md`.
  Free-Plan mit 50 Credits/Monat, Pro 20 $/Monat.
- **OpenSpec** (MIT): für bestehende Projekte; jede Änderung in `openspec/changes/<name>/`, Befehle `/openspec-propose`,
  `/openspec-apply-change`, `/openspec-archive-change`. Sendet standardmäßig anonyme Nutzungsdaten (abschaltbar mit `DO_NOT_TRACK=1`).
- **Ohne Extra-Werkzeug in Claude Code:** „Interview me until you could write the spec, then write it to SPEC.md“, danach
  eine neue Sitzung; Plan Mode mit `Shift+Tab`.

## Ehrlicher Hinweis

Spec, Plan, Aufgaben, Code und Tests haben wir selbst geschrieben und die Tests wirklich ausgeführt (siehe `outputs/`).
Spec Kit, Kiro, OpenSpec und Claude Code haben wir für dieses Beispiel **nicht** ausgeführt – im Video zeigen wir ihre Abläufe
so, wie die offiziellen Seiten sie beschreiben.

## Quellen (gelesen am 22.12.2026)

- GitHub-Blog (Den Delimarsky): „Spec-driven development with AI: Get started with a new open source toolkit“, 02.09.2025 –
  https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
- GitHub Spec Kit – https://github.com/github/spec-kit (v1.5.1) · spec-driven.md im selben Repository
- Kiro Doku: Specs – https://kiro.dev/docs/specs/ · Preise – https://kiro.dev/pricing
- OpenSpec – https://github.com/Fission-AI/OpenSpec
- Birgitta Böckeler: „Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl“, martinfowler.com, 15.10.2025 –
  https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- Claude Code Doku: Best practices – https://code.claude.com/docs/en/best-practices · Permission modes (Plan Mode) –
  https://code.claude.com/docs/en/permission-modes
