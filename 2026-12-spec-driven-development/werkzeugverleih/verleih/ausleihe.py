"""Werkzeugverleih – umgesetzt nach specs/001-ausleihe-mit-frist."""
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List

LEIHFRIST_TAGE = 14
HOECHSTENS_PRO_MITGLIED = 2


class AusleiheAbgelehnt(Exception):
    """Wird geworfen, wenn eine Ausleihe gegen A2 oder A3 verstößt."""


@dataclass
class Ausleihe:
    werkzeug: str
    mitglied: str
    rueckgabe_bis: date


class Verleih:
    def __init__(self) -> None:
        self._ausleihen: Dict[str, Ausleihe] = {}

    def ausleihen(self, werkzeug: str, mitglied: str, am: date) -> Ausleihe:
        if werkzeug in self._ausleihen:                                   # A2
            raise AusleiheAbgelehnt("Werkzeug ist schon verliehen")
        anzahl = sum(1 for a in self._ausleihen.values() if a.mitglied == mitglied)
        if anzahl >= HOECHSTENS_PRO_MITGLIED:                             # A3
            raise AusleiheAbgelehnt("Höchstens 2 Werkzeuge gleichzeitig")
        rueckgabe_bis = am + timedelta(days=LEIHFRIST_TAGE)               # A1
        ausleihe = Ausleihe(werkzeug, mitglied, rueckgabe_bis)
        self._ausleihen[werkzeug] = ausleihe
        return ausleihe

    def zurueckgeben(self, werkzeug: str) -> None:                       # A5
        self._ausleihen.pop(werkzeug, None)

    def ueberfaellige(self, heute: date) -> List[Ausleihe]:              # A4
        return [a for a in self._ausleihen.values() if heute > a.rueckgabe_bis]  # erst NACH der Frist
