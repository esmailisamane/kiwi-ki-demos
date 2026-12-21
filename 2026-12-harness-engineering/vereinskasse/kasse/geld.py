"""Geldbeträge der Vereinskasse.

Alle Beträge sind ganze Cent (int). 19,99 € ist also 1999.
"""


def euro_text(cent: int) -> str:
    """1999 -> '19,99 €'"""
    vorzeichen = "-" if cent < 0 else ""
    cent = abs(cent)
    return f"{vorzeichen}{cent // 100},{cent % 100:02d} €"


def prozent_von(cent: int, prozent: int) -> int:
    """Prozent eines Betrags, kaufmännisch auf ganze Cent gerundet (ab 0,5 aufrunden)."""
    if cent < 0 or prozent < 0:
        raise ValueError("Betrag und Prozent dürfen nicht negativ sein")
    return (cent * prozent + 50) // 100
