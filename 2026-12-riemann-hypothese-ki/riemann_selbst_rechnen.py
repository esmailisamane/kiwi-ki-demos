"""Riemann-Hypothese selbst nachrechnen - nur mit Python, ohne Zusatzpakete.

1. Primzahlen zählen und mit Riemanns Schätzung Li(x) vergleichen.
2. Die ersten Nullstellen der Zeta-Funktion auf der Linie Re(s) = 1/2 finden.
3. Zeigen: neben der Linie (Re(s) = 0.6) ist Zeta an derselben Höhe NICHT null.

Das beweist nichts - es zeigt nur, was die Vermutung sagt.
Rechenweg: Euler-Maclaurin-Summe für Zeta, Riemann-Siegel-Theta für Z(t).
"""
import cmath
import math

# Bernoulli-Zahlen B2, B4, ..., B20 für Euler-Maclaurin
BERNOULLI = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6,
             -3617 / 510, 43867 / 798, -174611 / 330]


def zeta(s: complex, n: int = 30) -> complex:
    """Riemanns Zeta-Funktion (auch links von Re(s)=1) per Euler-Maclaurin."""
    total = sum(k ** -s for k in range(1, n))
    total += n ** (1 - s) / (s - 1) + n ** -s / 2
    factor = s * n ** (-s - 1)          # s * N^(-s-1)
    for j, b in enumerate(BERNOULLI, start=1):
        total += b / math.factorial(2 * j) * factor
        # nächster Term: mal (s+2j-1)(s+2j) / N^2
        factor *= (s + 2 * j - 1) * (s + 2 * j) / n ** 2
    return total


def theta(t: float) -> float:
    """Riemann-Siegel-Theta (Stirling-Reihe, genau genug für t > 10)."""
    return (t / 2 * math.log(t / (2 * math.pi)) - t / 2 - math.pi / 8
            + 1 / (48 * t) + 7 / (5760 * t ** 3))


def z(t: float) -> float:
    """Hardy-Z-Funktion: reell, wechselt das Vorzeichen genau an Nullstellen auf der Linie."""
    return (cmath.exp(1j * theta(t)) * zeta(complex(0.5, t))).real


def nullstellen(bis: float, schritt: float = 0.05) -> list[float]:
    found, t, prev = [], 10.0, z(10.0)
    while t < bis:
        cur = z(t + schritt)
        if prev * cur < 0:                   # Vorzeichenwechsel -> Nullstelle
            a, b = t, t + schritt
            for _ in range(50):              # Bisektion
                m = (a + b) / 2
                if z(a) * z(m) <= 0:
                    b = m
                else:
                    a = m
            found.append((a + b) / 2)
        t, prev = t + schritt, cur
    return found


def primzahlen_bis(x: int) -> int:
    sieb = bytearray([1]) * (x + 1)
    sieb[0:2] = b"\x00\x00"
    for p in range(2, int(x ** 0.5) + 1):
        if sieb[p]:
            sieb[p * p::p] = bytearray(len(range(p * p, x + 1, p)))
    return sum(sieb)


def li(x: float) -> float:
    """Integrallogarithmus Li(x) = Integral von 2 bis x über 1/ln(t).

    Mit t = e^u wird daraus das Integral von ln 2 bis ln x über e^u / u (glatt, Simpson).
    """
    def f(u: float) -> float:
        return math.exp(u) / u

    n = 200_000
    a, b = math.log(2), math.log(x)
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    print("1) Primzahlen zählen vs. Riemanns Schätzung Li(x)")
    print(f"{'x':>12} {'Primzahlen':>11} {'Li(x)':>11} {'Abstand':>8} {'Wurzel x':>9}")
    for x in (1_000, 100_000, 10_000_000):
        p, l = primzahlen_bis(x), li(x)
        print(f"{x:>12,} {p:>11,} {l:>11,.0f} {l - p:>8,.0f} {math.sqrt(x):>9,.0f}")

    print("\n2) Erste Nullstellen von Zeta auf der Linie Re(s) = 1/2")
    for i, t in enumerate(nullstellen(50), start=1):
        print(f"   Nullstelle {i}: s = 0.5 + {t:.6f} i   |zeta| = {abs(zeta(complex(0.5, t))):.1e}")

    print("\n3) Gegenprobe neben der Linie (gleiche Höhe t = 14.134725)")
    for re in (0.5, 0.6, 0.8):
        print(f"   Re(s) = {re}:  |zeta(s)| = {abs(zeta(complex(re, 14.134725))):.6f}")
