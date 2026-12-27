"""Zeigt die neue MCP-Version 2026-07-28 von innen: ein einziger HTTP-Aufruf, ohne initialize und ohne Session.

Vorher in einem zweiten Terminal: python server.py --http
"""

import json
import urllib.request

VERSION = "2026-07-28"
koerper = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
        "name": "fristen_uebersicht",
        "arguments": {},
        "_meta": {
            "io.modelcontextprotocol/protocolVersion": VERSION,
            "io.modelcontextprotocol/clientCapabilities": {},
            "io.modelcontextprotocol/clientInfo": {"name": "ohne-handshake", "version": "1.0"},
        },
    },
}
kopf = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "MCP-Protocol-Version": VERSION,
    "Mcp-Method": "tools/call",
    "Mcp-Name": "fristen_uebersicht",
}
anfrage = urllib.request.Request("http://127.0.0.1:8000/mcp", json.dumps(koerper).encode(), kopf)
with urllib.request.urlopen(anfrage, timeout=10) as antwort:
    print("Status:", antwort.status, "| Session-ID:", antwort.headers.get("Mcp-Session-Id"))
    print(antwort.read().decode()[:700])
