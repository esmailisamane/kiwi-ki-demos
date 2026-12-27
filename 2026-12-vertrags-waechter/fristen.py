"""Rechnet Kündigungsfristen aus. Ein Programm statt des Sprachmodells: gleiche Eingabe, gleiches Ergebnis."""

import calendar
from datetime import date, timedelta


def plus_monate(tag: date, monate: int) -> date:
    """Verschiebt ein Datum um ganze Monate. Aus dem 31. wird bei Bedarf der letzte Tag des Monats."""
    index = tag.year * 12 + tag.month - 1 + monate
    jahr, monat = index // 12, index % 12 + 1
    return date(jahr, monat, min(tag.day, calendar.monthrange(jahr, monat)[1]))


def letzter_kuendigungstag(ende: date, frist_monate: int) -> date:
    """Letzter Tag, an dem die Kündigung beim Anbieter ankommen muss.

    Gerechnet wird ab dem Tag nach dem Vertragsende. Sonst gehen am Monatsende Tage verloren:
    Ende 28.02., Frist 1 Monat -> 31.01. und nicht 28.01.
    """
    return plus_monate(ende + timedelta(days=1), -frist_monate) - timedelta(days=1)


def frist(vertrag: dict, heute: date) -> dict:
    """Status, Vertragsende und letzter Kündigungstag eines Vertrags, gesehen von heute."""
    if vertrag["gekuendigt"]:
        return {"status": "schon gekündigt", "vertragsende": vertrag["ende"]}

    ende = date.fromisoformat(vertrag["ende"])
    monate = vertrag["frist_monate"]
    verpasst = None
    while (tag := letzter_kuendigungstag(ende, monate)) < heute:
        if vertrag["verlaengerung_monate"] == 0:  # läuft danach unbefristet weiter
            return {
                "status": "jederzeit kündbar",
                "fruehestes_ende_bei_kuendigung_heute": max(ende, plus_monate(heute, monate)).isoformat(),
            }
        verpasst = verpasst or tag
        # Vom Folgetag aus rechnen, damit ein Monatsende ein Monatsende bleibt.
        ende = plus_monate(ende + timedelta(days=1), vertrag["verlaengerung_monate"]) - timedelta(days=1)

    ergebnis = {
        "status": "Frist läuft",
        "vertragsende": ende.isoformat(),
        "letzter_kuendigungstag": tag.isoformat(),
        "tage_uebrig": (tag - heute).days,
    }
    if verpasst:
        ergebnis["verpasste_frist"] = verpasst.isoformat()
    return ergebnis
