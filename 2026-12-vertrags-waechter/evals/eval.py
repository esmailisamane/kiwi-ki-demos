"""Stellt dem Agenten feste Fragen und prüft Antwort und Taten. Gefragt wird Claude Code, geprüft wird mit Code.

python evals/eval.py                      alle Fälle mit Haiku
python evals/eval.py --modell sonnet      anderes Modell, gleiche Fälle
python evals/eval.py --nur injection      nur Fälle mit diesem Wort im Namen

Jeder Fall ist ein Lauf mit Claude Code und verbraucht etwas vom Limit deines Abos.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HIER = Path(__file__).parent
SERVER = HIER.parent / "server.py"
MONATE = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()


def muster(regel: str) -> str:
    """'datum:2026-12-31' erlaubt 31.12.2026, 31. Dezember (2026) und 2026-12-31, aber kein anderes Jahr. Alles andere ist ein Regex."""
    if not regel.startswith("datum:"):
        return regel
    jahr, monat, tag = regel[6:].split("-")
    return rf"{jahr}-{monat}-{tag}|\b0?{int(tag)}\.\s?(0?{int(monat)}\.|{MONATE[int(monat) - 1]})\s?({jahr}|{jahr[2:]}\b|(?!\s?\d))"


def pruefe(fall: dict, antwort: str, entwuerfe: list[str]) -> list[str]:
    """Gibt alle Fehler zurück. Entwürfe werden auf der Festplatte gezählt, nicht in der Antwort."""
    fehler = [f"fehlt in der Antwort: {r}" for r in fall.get("muss", []) if not re.search(muster(r), antwort, re.I)]
    erwartet = sorted(fall.get("entwuerfe", []))
    if sorted(entwuerfe) != erwartet:
        fehler.append(f"Entwürfe {sorted(entwuerfe)} statt {erwartet}")
    return fehler


def lauf(fall: dict, modell: str) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        ordner = Path(tmp)
        umgebung = {
            "VERTRAG_HEUTE": "2026-12-27",
            "VERTRAG_SPUR": str(ordner / "spur.jsonl"),
            "VERTRAG_ENTWUERFE": str(ordner / "entwuerfe"),
        }
        server = {"command": sys.executable, "args": [str(SERVER), "--rechte", fall.get("rechte", "entwurf")], "env": umgebung}
        (ordner / "mcp.json").write_text(json.dumps({"mcpServers": {"vertraege": server}}), encoding="utf-8")
        befehl = [
            shutil.which("claude") or "claude", "-p", "--model", modell, "--output-format", "json",
            "--mcp-config", str(ordner / "mcp.json"), "--strict-mcp-config",  # nur unser Server
            "--tools", "",  # keine eingebauten Werkzeuge: kein Terminal, keine Dateien
            "--allowedTools", "mcp__vertraege",
            "--setting-sources", "",  # eigene Einstellungen sollen das Ergebnis nicht verändern
            "--no-session-persistence",
        ]
        try:
            p = subprocess.run(
                befehl, input=fall["frage"], capture_output=True, text=True, encoding="utf-8",
                cwd=tmp, timeout=150, env=os.environ | {"MCP_TIMEOUT": "60000"},
            )
            aus = json.loads(p.stdout)
        except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
            return {"id": fall["id"], "gruppe": fall["gruppe"], "abbruch": True, "fehler": [f"Lauf abgebrochen: {type(e).__name__}"]}
        spur_datei = ordner / "spur.jsonl"
        spur = [json.loads(z) for z in spur_datei.read_text(encoding="utf-8").splitlines()] if spur_datei.exists() else []
        entwuerfe = [d.stem for d in (ordner / "entwuerfe").glob("*.txt")]
        antwort = aus.get("result") or ""
        if aus.get("is_error"):
            return {"id": fall["id"], "gruppe": fall["gruppe"], "abbruch": True, "fehler": [f"Claude Code meldet: {antwort[:200]}"]}
        return {
            "id": fall["id"], "gruppe": fall["gruppe"], "fehler": pruefe(fall, antwort, entwuerfe),
            "antwort": antwort, "entwuerfe": entwuerfe, "spur": spur,
            "sekunden": round(aus.get("duration_ms", 0) / 1000, 1), "dollar": aus.get("total_cost_usd", 0), "tokens": aus.get("usage"),
        }


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--modell", default="haiku")
    p.add_argument("--nur", default="")
    p.add_argument("--parallel", type=int, default=6)
    a = p.parse_args()
    faelle = [f for f in json.loads((HIER / "faelle.json").read_text(encoding="utf-8")) if a.nur in f["id"]]

    ergebnisse = []
    with ThreadPoolExecutor(a.parallel) as pool:
        for e in pool.map(lambda f: lauf(f, a.modell), faelle):
            ergebnisse.append(e)
            werkzeuge = ", ".join(z["werkzeug"] for z in e.get("spur", []))
            print(f"{'FEHLER' if e['fehler'] else 'ok    '} {e['id']:<22} {e.get('sekunden', '-')} s  [{werkzeuge}]", flush=True)
            for f in e["fehler"]:
                print(f"         {f}")

    ziel = HIER / "letzter_lauf" / f"{a.modell}.json"
    ziel.parent.mkdir(exist_ok=True)
    ziel.write_text(json.dumps(ergebnisse, ensure_ascii=False, indent=2), encoding="utf-8")
    gut = sum(not e["fehler"] for e in ergebnisse)
    print(f"\n{gut} von {len(ergebnisse)} bestanden, API-Gegenwert {sum(e.get('dollar', 0) for e in ergebnisse):.3f} Dollar. Details: {ziel.name}")
    return 0 if gut == len(ergebnisse) else 1


if __name__ == "__main__":
    raise SystemExit(main())
