# Spec 001: Ausleihe mit Frist

## Ziel
Mitglieder des Repair-Cafés leihen Werkzeuge aus.
Das Team sieht sofort, wer ein Werkzeug zu lange hat.

## Nutzer
- Mitglied: leiht aus und gibt zurück.
- Ausgabe-Team: sieht die Liste der überfälligen Ausleihen.

## Anforderungen (WENN ... DANN MUSS DAS SYSTEM ...)
- **A1** WENN ein Mitglied ein freies Werkzeug ausleiht,
  DANN MUSS DAS SYSTEM das Rückgabedatum auf Ausleihdatum + 14 Tage setzen.
- **A2** WENN ein Werkzeug schon verliehen ist,
  DANN MUSS DAS SYSTEM die Ausleihe ablehnen: „Werkzeug ist schon verliehen“.
- **A3** WENN ein Mitglied schon 2 Werkzeuge hat,
  DANN MUSS DAS SYSTEM eine dritte Ausleihe ablehnen:
  „Höchstens 2 Werkzeuge gleichzeitig“.
- **A4** WENN der heutige Tag NACH dem Rückgabedatum liegt,
  DANN MUSS DAS SYSTEM die Ausleihe als überfällig melden.
  Am Rückgabedatum selbst ist sie noch pünktlich.
- **A5** WENN ein Werkzeug zurückgegeben wird,
  DANN MUSS DAS SYSTEM es wieder als frei führen.

## Akzeptanzkriterien (Beispiele)
- Ausleihe am 1. März → Rückgabedatum 15. März.
- Am 15. März: nicht überfällig. Am 16. März: überfällig.
- Bohrmaschine verliehen → zweite Ausleihe der Bohrmaschine abgelehnt.
- Mitglied mit Säge und Bohrmaschine → Akkuschrauber abgelehnt.

## Geklärt
- ~~[KLÄRUNG NÖTIG: Zählen Wochenenden und Feiertage mit?]~~
  → Ja, es zählen Kalendertage.

## Nicht Teil dieser Spec
- Gebühren, E-Mail-Erinnerungen, Anmeldung.
