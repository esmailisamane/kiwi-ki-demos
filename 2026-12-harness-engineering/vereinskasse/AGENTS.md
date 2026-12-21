# Vereinskasse – Hinweise für Coding-Agenten

Python-Bibliothek: Beiträge und Kassenbuch eines Sportvereins.

## Befehle
- Tests: `uv run pytest -q`
- Regeln prüfen: `uv run python werkzeuge/pruefe_regeln.py`
- Nichts mit `pip install` installieren. Fehlt ein Paket: fragen.

## Regeln (jede Zeile stammt aus einem echten Fehler)
- Beträge sind ganze Cent (`int`), nie `float`.
- Tests nie abschalten oder löschen. Code reparieren, nicht Test.
- Erst fertig melden, wenn `uv run pytest -q` grün ist.

## Wo steht was
- docs/geld.md – wie wir mit Geld rechnen und runden
- docs/aufbau.md – welcher Ordner wofür da ist
- fortschritt.md – was zuletzt passiert ist, was als Nächstes kommt
