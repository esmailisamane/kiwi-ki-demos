# Rechnen mit Geld

- Jeder Betrag ist ein `int` in Cent: 19,99 € = `1999`.
- Warum? `float` ist im Computer nur ungefähr:
  `1.10 + 2.20` ergibt `3.3000000000000003`,
  `int(4.35 * 100)` ergibt `434` – ein Cent ist weg.
- Prozent: `prozent_von(cent, prozent)` aus `kasse/geld.py`,
  kaufmännisch gerundet (ab 0,5 Cent auf).
- Anzeige: `euro_text(cent)` macht aus `5997` den Text `59,97 €`.
