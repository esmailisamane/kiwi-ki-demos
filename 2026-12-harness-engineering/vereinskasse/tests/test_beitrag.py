import pytest

from kasse.beitrag import familienbeitrag, summe
from kasse.geld import euro_text, prozent_von


def test_summe_in_cent():
    # 1,10 € + 2,20 € = 3,30 € (float: 3.3000000000000003)
    assert summe([110, 220]) == 330


def test_euro_text():
    assert euro_text(5997) == "59,97 €"
    assert euro_text(5) == "0,05 €"


def test_prozent_kaufmaennisch_gerundet():
    assert prozent_von(6000, 15) == 900
    assert prozent_von(1999, 15) == 300  # 299,85 Cent -> 300


def test_familie_mit_einem_mitglied():
    assert familienbeitrag(1) == 6000


def test_familie_mit_drei_mitgliedern():
    # 60,00 € + 2 × 51,00 € = 162,00 €
    assert familienbeitrag(3) == 16200


def test_familie_ohne_mitglied_ist_fehler():
    with pytest.raises(ValueError):
        familienbeitrag(0)
