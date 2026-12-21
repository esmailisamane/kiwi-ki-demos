"""Mitgliedsbeiträge berechnen."""

from kasse.geld import prozent_von

JAHRESBEITRAG = 6000  # 60,00 € in Cent
FAMILIEN_RABATT = 15  # Prozent für jedes weitere Familienmitglied


def summe(betraege: list[int]) -> int:
    """Summe mehrerer Beträge in Cent."""
    return sum(betraege)


def familienbeitrag(anzahl: int) -> int:
    """Das erste Mitglied zahlt voll, jedes weitere 15 % weniger."""
    if anzahl < 1:
        raise ValueError("Eine Familie hat mindestens ein Mitglied")
    weitere = anzahl - 1
    rabatt = prozent_von(JAHRESBEITRAG, FAMILIEN_RABATT)
    return JAHRESBEITRAG + weitere * (JAHRESBEITRAG - rabatt)
