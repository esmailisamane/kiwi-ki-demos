"""Ein Test je Akzeptanzkriterium aus specs/001-ausleihe-mit-frist/spec.md."""
import unittest
from datetime import date

from verleih.ausleihe import AusleiheAbgelehnt, Verleih


class TestAusleihe(unittest.TestCase):
    def setUp(self):
        self.verleih = Verleih()

    def test_a1_rueckgabedatum_nach_14_tagen(self):
        ausleihe = self.verleih.ausleihen("Bohrmaschine", "Mina", am=date(2027, 3, 1))
        self.assertEqual(ausleihe.rueckgabe_bis, date(2027, 3, 15))

    def test_a2_verliehenes_werkzeug_abgelehnt(self):
        self.verleih.ausleihen("Bohrmaschine", "Mina", am=date(2027, 3, 1))
        with self.assertRaisesRegex(AusleiheAbgelehnt, "Werkzeug ist schon verliehen"):
            self.verleih.ausleihen("Bohrmaschine", "Jonas", am=date(2027, 3, 2))

    def test_a3_hoechstens_zwei_werkzeuge(self):
        self.verleih.ausleihen("Säge", "Mina", am=date(2027, 3, 1))
        self.verleih.ausleihen("Bohrmaschine", "Mina", am=date(2027, 3, 1))
        with self.assertRaisesRegex(AusleiheAbgelehnt, "Höchstens 2 Werkzeuge gleichzeitig"):
            self.verleih.ausleihen("Akkuschrauber", "Mina", am=date(2027, 3, 2))

    def test_a4_am_rueckgabedatum_noch_puenktlich(self):
        self.verleih.ausleihen("Bohrmaschine", "Mina", am=date(2027, 3, 1))
        self.assertEqual(self.verleih.ueberfaellige(heute=date(2027, 3, 15)), [])

    def test_a4_am_tag_danach_ueberfaellig(self):
        self.verleih.ausleihen("Bohrmaschine", "Mina", am=date(2027, 3, 1))
        faellig = self.verleih.ueberfaellige(heute=date(2027, 3, 16))
        self.assertEqual([a.werkzeug for a in faellig], ["Bohrmaschine"])

    def test_a5_zurueckgegeben_wieder_frei(self):
        self.verleih.ausleihen("Bohrmaschine", "Mina", am=date(2027, 3, 1))
        self.verleih.zurueckgeben("Bohrmaschine")
        ausleihe = self.verleih.ausleihen("Bohrmaschine", "Jonas", am=date(2027, 3, 5))
        self.assertEqual(ausleihe.mitglied, "Jonas")


if __name__ == "__main__":
    unittest.main()
