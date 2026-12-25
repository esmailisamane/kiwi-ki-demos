"""Der Fehler aus dem Video: Ein Cache, der jede Antwort speichert, verrät fremde Bestellungen."""
from shopbot import Shopbot

FRAGE = "Wo ist meine Bestellung?"

print("--- Falsch: alles wird gespeichert ---")
bot, cache = Shopbot(), {}
for kunde in ("lena", "tom"):
    if FRAGE not in cache:
        cache[FRAGE] = bot.frage(kunde, FRAGE)
    print(f"{kunde}: {cache[FRAGE]}")

print("--- Richtig: nur allgemeine Fragen ---")
bot = Shopbot()
for kunde in ("lena", "tom"):
    print(f"{kunde}: {bot.frage(kunde, FRAGE)}")
