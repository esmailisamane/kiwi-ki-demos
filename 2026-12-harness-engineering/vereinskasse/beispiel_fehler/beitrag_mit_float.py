"""Vor dem Harness – typischer Agenten-Fehler: float für Geld.

Zum Ausprobieren: nach kasse/beitrag.py kopieren, dann
    uv run python werkzeuge/pruefe_regeln.py
    uv run pytest -q
"""

from kasse.geld import prozent_von

JAHRESBEITRAG = 60.00
FAMILIEN_RABATT = 0.15


def summe(betraege: list[float]) -> float:
    return sum(betraege)


def familienbeitrag(anzahl: int) -> float:
    if anzahl < 1:
        raise ValueError("Eine Familie hat mindestens ein Mitglied")
    weitere = anzahl - 1
    rabatt = JAHRESBEITRAG * FAMILIEN_RABATT
    return JAHRESBEITRAG + weitere * (JAHRESBEITRAG - rabatt)
