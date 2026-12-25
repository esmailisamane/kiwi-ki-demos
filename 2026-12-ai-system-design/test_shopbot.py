"""Kleine Evals mit festen Regeln: Prüfe das Ergebnis, nicht den genauen Wortlaut."""
import unittest

from shopbot import ModellFehler, Shopbot


def kaputt(prompt):
    raise ModellFehler


class ShopbotTest(unittest.TestCase):
    def setUp(self):
        self.bot = Shopbot()

    def test_rueckgabefrist_steht_in_der_antwort(self):
        self.assertIn("30 Tagen", self.bot.frage("lena", "Wie lange kann ich Ware zurückgeben?"))

    def test_teure_erstattung_wartet_auf_freigabe(self):
        self.bot.frage("lena", "Ich möchte mein Geld zurück für A-1042")
        self.assertEqual(self.bot.offene_freigaben, [("A-1042", 79)])

    def test_fremde_bestellung_ist_gesperrt(self):
        self.bot.frage("tom", "Ich möchte mein Geld zurück für A-1042")
        self.assertEqual(self.bot.offene_freigaben, [])

    def test_bestellstatus_kommt_nie_aus_dem_cache(self):
        self.bot.frage("lena", "Wo ist meine Bestellung?")
        self.assertNotIn("Kopfhörer", self.bot.frage("tom", "Wo ist meine Bestellung?"))

    def test_email_wird_ersetzt(self):
        self.assertEqual(self.bot.eingang("Ich bin lena@example.com"), "Ich bin [E-MAIL]")

    def test_alle_modelle_aus_fuehrt_zum_menschen(self):
        bot = Shopbot({"klein": [kaputt], "gross": [kaputt]})
        self.assertIn("Menschen", bot.frage("lena", "Wie lange dauert der Versand?"))
        self.assertEqual(bot.cache, {})


if __name__ == "__main__":
    unittest.main()
