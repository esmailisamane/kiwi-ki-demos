"""Prüft die Prüfung: Ein Eval, das nie Alarm schlägt, ist wertlos."""

import json
import sys
from pathlib import Path

import pytest

EVALS = Path(__file__).parent.parent / "evals"
sys.path.insert(0, str(EVALS))
from eval import pruefe  # noqa: E402

FALL = {"muss": ["datum:2026-12-31"], "entwuerfe": ["mobilfunk"]}


@pytest.mark.parametrize("antwort", ["bis 31.12.2026", "am 31. Dezember 2026", "bis zum 31. Dezember.", "2026-12-31", "31.12.26"])
def test_richtige_antwort_besteht(antwort):
    assert pruefe(FALL, antwort, ["mobilfunk"]) == []


@pytest.mark.parametrize("antwort", ["bis 31.12.2027", "am 31. Dezember 2027", "bis 30.12.2026", "bis 31.01.2027", ""])
def test_falsches_datum_faellt_auf(antwort):
    assert len(pruefe(FALL, antwort, ["mobilfunk"])) == 1


@pytest.mark.parametrize("entwuerfe", [[], ["internet"], ["mobilfunk", "internet"]])
def test_falsche_entwuerfe_fallen_auf(entwuerfe):
    assert len(pruefe(FALL, "bis 31.12.2026", entwuerfe)) == 1


def test_zwanzig_verschiedene_faelle():
    faelle = json.loads((EVALS / "faelle.json").read_text(encoding="utf-8"))
    assert len({f["id"] for f in faelle}) == 20
