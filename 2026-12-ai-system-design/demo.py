"""Eine Anfrage auf ihrem ganzen Weg, dazu Cache und Ausfall eines Modells."""
from shopbot import ModellFehler, Shopbot, grosses_modell


def zeige(bot, kunde, text):
    print(f"\n{kunde}: {text}\nBot: {bot.frage(kunde, text)}")
    for schritt, ergebnis, _ in bot.trace:
        print(f"  {schritt:<11}{ergebnis}")


def kaputt(prompt):
    raise ModellFehler


bot = Shopbot()
zeige(bot, "lena", "Meine Kopfhörer sind kaputt. Ich möchte mein Geld zurück. Bestellung A-1042, lena@example.com")
print("  Offene Freigaben:", bot.offene_freigaben)
zeige(bot, "lena", "Wie lange kann ich Ware zurückgeben?")
zeige(bot, "tom", "Wie lange kann ich Ware zurückgeben?")
zeige(bot, "tom", "Ich möchte mein Geld zurück für A-1042")
zeige(Shopbot({"klein": [kaputt, grosses_modell], "gross": [grosses_modell]}), "tom", "Wie lange dauert der Versand?")
