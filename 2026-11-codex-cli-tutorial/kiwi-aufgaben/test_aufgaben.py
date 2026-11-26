import pytest

from aufgaben import erledigt, hinzufuegen


def test_hinzufuegen():
    aufgaben = []
    hinzufuegen(aufgaben, "Milch")
    assert aufgaben == [{"text": "Milch", "fertig": False}]


def test_erledigt():
    aufgaben = [{"text": "Milch", "fertig": False}]
    erledigt(aufgaben, 1)
    assert aufgaben[0]["fertig"] is True


def test_erledigt_unbekannte_nummer():
    aufgaben = [{"text": "Milch", "fertig": False}]
    with pytest.raises(ValueError, match="gibt es nicht"):
        erledigt(aufgaben, 5)
