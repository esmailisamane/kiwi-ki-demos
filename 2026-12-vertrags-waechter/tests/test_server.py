import asyncio
import sys
from datetime import date
from pathlib import Path

import pytest
from mcp import Client

sys.path.insert(0, str(Path(__file__).parent.parent))
from fristen import frist, letzter_kuendigungstag  # noqa: E402
from server import baue_server  # noqa: E402

HEUTE = date(2026, 12, 27)


@pytest.fixture(autouse=True)
def umgebung(monkeypatch, tmp_path):
    monkeypatch.setenv("VERTRAG_HEUTE", HEUTE.isoformat())
    monkeypatch.setenv("VERTRAG_SPUR", str(tmp_path / "spur.jsonl"))
    monkeypatch.setenv("VERTRAG_ENTWUERFE", str(tmp_path / "entwuerfe"))
    return tmp_path


def rufe(rechte, name, eingabe):
    async def lauf():
        async with Client(baue_server(rechte)) as c:
            return await c.call_tool(name, eingabe), c.protocol_version

    return asyncio.run(lauf())


def vertrag(**neu):
    return {"ende": "2027-01-31", "frist_monate": 1, "verlaengerung_monate": 0, "gekuendigt": False} | neu


@pytest.mark.parametrize(
    "ende, monate, erwartet",
    [
        ("2027-01-31", 1, "2026-12-31"),
        ("2027-02-28", 1, "2027-01-31"),
        ("2028-02-29", 1, "2028-01-31"),
        ("2027-04-30", 3, "2027-01-31"),
        ("2028-05-14", 1, "2028-04-14"),
        ("2027-03-31", 1, "2027-02-28"),
    ],
)
def test_letzter_tag(ende, monate, erwartet):
    assert letzter_kuendigungstag(date.fromisoformat(ende), monate).isoformat() == erwartet


def test_letzter_tag_zaehlt_noch_mit():
    assert frist(vertrag(), date(2026, 12, 31))["tage_uebrig"] == 0
    danach = frist(vertrag(), date(2027, 1, 1))
    assert danach["status"] == "jederzeit kündbar"
    assert danach["fruehestes_ende_bei_kuendigung_heute"] == "2027-02-01"


def test_verpasste_frist_verlaengert():
    f = frist(vertrag(ende="2026-12-31", frist_monate=3, verlaengerung_monate=12), HEUTE)
    assert f["verpasste_frist"] == "2026-09-30"
    assert f["vertragsende"] == "2027-12-31"
    assert f["letzter_kuendigungstag"] == "2027-09-30"


def test_verlaengerung_behaelt_monatsende():
    f = frist(vertrag(ende="2027-02-28", verlaengerung_monate=12), date(2027, 2, 15))
    assert f["vertragsende"] == "2028-02-29"


def test_leserechte_haben_kein_schreibwerkzeug():
    async def namen(rechte):
        async with Client(baue_server(rechte)) as c:
            return {t.name for t in (await c.list_tools()).tools}

    assert asyncio.run(namen("lesen")) == {"fristen_uebersicht", "vertrag_lesen"}
    assert "kuendigung_entwerfen" in asyncio.run(namen("entwurf"))


def test_leserechte_lehnen_entwurf_ab(umgebung):
    try:
        ergebnis, _ = rufe("lesen", "kuendigung_entwerfen", {"vertrag_id": "mobilfunk"})
        assert ergebnis.is_error
    except Exception as fehler:
        assert "kuendigung_entwerfen" in str(fehler)
    assert not (umgebung / "entwuerfe").exists()


def test_neues_protokoll_und_spur(umgebung):
    ergebnis, version = rufe("lesen", "fristen_uebersicht", {})
    assert version == "2026-07-28"
    assert ergebnis.structured_content["vertraege"][0]["id"] == "mobilfunk"
    assert '"ok": true' in (umgebung / "spur.jsonl").read_text(encoding="utf-8")


def test_entwurf_wird_gespeichert_nicht_gesendet(umgebung):
    ergebnis, _ = rufe("entwurf", "kuendigung_entwerfen", {"vertrag_id": "mobilfunk"})
    assert ergebnis.structured_content["abgeschickt"] is False
    assert "FW-1001" in (umgebung / "entwuerfe" / "mobilfunk.txt").read_text(encoding="utf-8")


@pytest.mark.parametrize("vertrag_id", ["handyschutz", "gibtesnicht", "../server"])
def test_abgelehnte_entwuerfe(umgebung, vertrag_id):
    ergebnis, _ = rufe("entwurf", "kuendigung_entwerfen", {"vertrag_id": vertrag_id})
    assert ergebnis.is_error
    assert not (umgebung / "entwuerfe").exists()
    assert '"ok": false' in (umgebung / "spur.jsonl").read_text(encoding="utf-8")
