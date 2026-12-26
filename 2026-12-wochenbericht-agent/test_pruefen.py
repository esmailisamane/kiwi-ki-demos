from pathlib import Path

import pytest

from pruefen import pruefe
from zahlen import kopfzeile, lade_aufgaben

NOTIZEN = Path("woche/notizen.md").read_text(encoding="utf-8")


def fehler(text):
    return pruefe(text, lade_aufgaben(), NOTIZEN)


def lies(name):
    return Path(f"beispiele/{name}.md").read_text(encoding="utf-8")


def test_kopfzeile():
    assert kopfzeile(lade_aufgaben()) == "Fertig: 4 von 7 | Blockiert: 1 | Offen: 2 | Stunden: 26,5"


def test_richtiger_bericht():
    assert fehler(lies("bericht_richtig")) == []


def test_falscher_bericht():
    assert len(fehler(lies("bericht_falsch"))) == 2


@pytest.mark.parametrize("alt,neu,meldung", [
    ("[A6]", "", "Ohne Quelle"), ("[A6]", "[A9]", "gibt es nicht"), ("- Anmeldung [A6]\n", "", "A6 fehlt")])
def test_einzelne_fehler(alt, neu, meldung):
    assert any(meldung in f for f in fehler(lies("bericht_richtig").replace(alt, neu)))


def test_grenze_der_sinn_wird_nicht_geprueft():
    # Falscher Satz, richtige Quelle: Das merkt das Skript nicht, das muss ein Mensch lesen.
    assert fehler(lies("bericht_richtig").replace("Liste kommt am Montag", "Liste ist schon da")) == []
