# Riemann-Hypothese selbst nachrechnen

Code zum Video **„Riemann-Hypothese gelöst? Was die KI wirklich bewiesen hat“** (KIwi, 15.12.2026).

Ein kleines Python-Programm **ohne Zusatzpakete**, das zeigt, was die Riemannsche Vermutung sagt. Es beweist nichts.
Es macht die Aussage nur sichtbar:

1. **Primzahlen zählen** und mit der Schätzung Li(x) vergleichen (der Abstand bleibt klein, ungefähr in der Größe √x).
2. **Die ersten zehn Nullstellen** der Zeta-Funktion auf der Linie Re(s) = ½ finden.
3. **Gegenprobe:** neben der Linie (Re(s) = 0,6 und 0,8) ist Zeta an derselben Höhe *nicht* null.

## Starten

```bash
python riemann_selbst_rechnen.py
```

Getestet mit Python 3.12 am 15.12.2026, Laufzeit wenige Sekunden. Die Ausgabe des Laufs aus dem Video steht in [`outputs/lauf.txt`](outputs/lauf.txt).

## Echte Ausgabe (gekürzt)

```text
           x  Primzahlen       Li(x)  Abstand  Wurzel x
       1,000         168         177        9        32
     100,000       9,592       9,629       37       316
  10,000,000     664,579     664,917      338     3,162

   Nullstelle 1: s = 0.5 + 14.134725 i   |zeta| = 4.9e-15
   Nullstelle 2: s = 0.5 + 21.022040 i   |zeta| = 2.2e-15
   ...
   Re(s) = 0.6:  |zeta(s)| = 0.076188
```

## Wie es rechnet

- **Zeta-Funktion:** Euler-Maclaurin-Summe (erste 29 Glieder direkt, dann ein Korrekturterm mit Bernoulli-Zahlen).
  So kann man Zeta auch links von Re(s) = 1 auswerten, wo die einfache Summe nicht mehr funktioniert.
- **Nullstellen auf der Linie:** Hardy-Z-Funktion Z(t) = e^(iθ(t)) · ζ(½ + it) ist reell. Wo sie das Vorzeichen wechselt, liegt
  eine Nullstelle. Bisektion macht sie genau.
- **Li(x):** Integral von 2 bis x über 1/ln(t), mit der Simpson-Regel.

## Der echte Fehler aus dem Video

Die erste Version hat Li(x) direkt in t integriert, mit 200.000 gleich großen Schritten. Bei x = 10 Millionen ist ein Schritt 50 breit.
Am Anfang der Kurve (bei t = 2 bis 50) ändert sich 1/ln(t) aber stark, also ist der Schritt dort zu grob.
Ergebnis: **664.932** statt **664.917** (15 zu viel).

Die Korrektur: mit t = e^u wird daraus das Integral über e^u/u, und diese Kurve ist glatt. Danach passt der Abstand (338) zu den
Tabellenwerten.

## Quellen zum Video

- Lean FRO + Mathlib Initiative: [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) (21.11.2026)
- Mathlib-Definition `RiemannHypothesis`: [`Mathlib/NumberTheory/LSeries/RiemannZeta.lean`](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/NumberTheory/LSeries/RiemannZeta.lean)
- Scientific American: [Anthropic mathematician claims to prove Riemann hypothesis](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/) (20./21.11.2026)
- phys.org / AFP: [Anthropic researcher says he and Claude proved the Riemann hypothesis](https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html) (20.11.2026)
- Scientific American: [Dueling claims of Riemann hypothesis proofs emerge](https://www.scientificamerican.com/article/dueling-claims-of-riemann-hypothesis-proofs-emerge/) (20.11.2026)
- The Decoder: [Clay Mathematics Institute … won't pay until humans understand it](https://the-decoder.com/clay-mathematics-institute-calls-the-riemann-proof-a-moment-of-enormous-historic-significance-but-wont-pay-until-humans-understand-it/) (06.12.2026)
- OpenAI: [github.com/openai/math](https://github.com/openai/math) (12.12.2026)
- Michael Rubinstein: [Lean-Prüfung der OpenAI-Formalisierung](https://mrubinst.github.io/openai-erh-lean-check/) (12.12.2026)
- Wikipedia: [Alpöge's proof of the Riemann hypothesis](https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis), [Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis)

Stand: 15.12.2026. Die Prüfung der neuen Behauptungen läuft noch – bitte die Quellen für den aktuellen Stand ansehen.
