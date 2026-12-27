import json
from pathlib import Path
from typing import Any

from mcp.server import MCPServer

DATEI = Path(__file__).parent / "daten" / "vertraege.json"
server = MCPServer("vertraege")


@server.tool()
def vertraege_zeigen() -> dict[str, Any]:
    """Zeigt alle Verträge mit Anbieter, Kosten im Monat und Vertragsende."""
    return json.loads(DATEI.read_text(encoding="utf-8"))


if __name__ == "__main__":
    server.run("stdio")
