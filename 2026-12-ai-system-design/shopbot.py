"""Shop-Assistent: ein kleines AI-System zum Nachlesen (nur Standardbibliothek, kein API-Schlüssel).

Die Modelle sind Platzhalter-Funktionen. Es geht um die Architektur drumherum:
Eingang -> Router -> Cache -> Daten -> Aktion mit Freigabe -> Gateway -> Ausgang, und überall ein Trace.
"""
import re
import time

WISSEN = {
    "rueckgabe": "Du kannst Ware innerhalb von 30 Tagen nach der Lieferung zurückgeben.",
    "versand": "Der Versand dauert zwei bis vier Werktage.",
}
STICHWORTE = {"rueckgabe": ["zurückgeben", "rückgabe", "umtausch"], "versand": ["versand", "lieferzeit"]}
BESTELLUNGEN = {
    "A-1042": {"kunde": "lena", "artikel": "Kopfhörer", "preis": 79, "status": "zugestellt", "tage": 12},
    "A-1043": {"kunde": "tom", "artikel": "USB-Kabel", "preis": 9, "status": "unterwegs", "tage": 0},
}
FREIGABE_AB = 50  # Euro: ab hier entscheidet ein Mensch
RUECKGABE_TAGE = 30


class ModellFehler(Exception):
    """Ein Anbieter antwortet nicht."""


def kleines_modell(prompt):
    return "Antwort: " + prompt


def grosses_modell(prompt):
    return "Ausführliche Antwort: " + prompt


class Shopbot:
    def __init__(self, modelle=None):
        # Reihenfolge = Fallback: Fällt das erste Modell aus, kommt das nächste dran.
        self.modelle = modelle or {
            "klein": [kleines_modell, grosses_modell],
            "gross": [grosses_modell, kleines_modell],
        }
        self.cache = {}
        self.offene_freigaben = []
        self.trace = []

    def merke(self, schritt, ergebnis):
        self.trace.append((schritt, ergebnis, time.perf_counter()))

    def eingang(self, text):
        """Persönliche Daten ersetzen, bevor der Text zu einem Modell geht."""
        sauber = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[E-MAIL]", text)
        self.merke("Eingang", "E-Mail ersetzt" if sauber != text else "ok")
        return sauber

    def router(self, text):
        klein = text.lower()
        if "geld zurück" in klein or "erstatt" in klein:
            weg = "erstattung"
        elif "bestellung" in klein or "paket" in klein:
            weg = "bestellung"
        elif any(w in klein for worte in STICHWORTE.values() for w in worte):
            weg = "faq"
        else:
            weg = "mensch"
        self.merke("Router", weg)
        return weg

    def suche(self, text):
        """Stark vereinfacht. In echten Projekten steht hier RAG."""
        treffer = [WISSEN[t] for t, worte in STICHWORTE.items() if any(w in text.lower() for w in worte)]
        self.merke("Suche", f"{len(treffer)} Treffer")
        return " ".join(treffer)

    def bestellung(self, kunde, text):
        """Der Code prüft, wem die Bestellung gehört. Nicht das Modell."""
        nummer = re.search(r"A-\d{4}", text)
        eigene = {n: b for n, b in BESTELLUNGEN.items() if b["kunde"] == kunde}
        gefunden = nummer.group() if nummer else next(iter(eigene), None)
        self.merke("Bestellung", gefunden if gefunden in eigene else "kein Zugriff")
        return (gefunden, eigene[gefunden]) if gefunden in eigene else (None, None)

    def erstattung(self, kunde, text):
        nummer, b = self.bestellung(kunde, text)
        if not b:
            return "Zu dieser Bestellung finden wir nichts in deinem Konto."
        if b["tage"] > RUECKGABE_TAGE:
            return "Die Rückgabefrist ist leider vorbei."
        if b["preis"] >= FREIGABE_AB:
            self.offene_freigaben.append((nummer, b["preis"]))
            self.merke("Freigabe", f"wartet auf Mensch: {nummer}, {b['preis']} Euro")
            return f"Die Erstattung für {b['artikel']} wird geprüft."
        self.merke("Freigabe", "automatisch")
        return f"Die Erstattung für {b['artikel']} ist vorgemerkt."

    def gateway(self, groesse, prompt):
        """Eine Tür zu allen Modellen, mit Fallback."""
        for modell in self.modelle[groesse]:
            try:
                antwort = modell(prompt)
                self.merke("Gateway", modell.__name__)
                return antwort
            except ModellFehler:
                self.merke("Gateway", f"{modell.__name__} ausgefallen")
        return "Gerade geht es nicht. Wir verbinden dich mit einem Menschen."

    def ausgang(self, antwort):
        ok = bool(antwort.strip()) and "@" not in antwort
        self.merke("Ausgang", "ok" if ok else "gestoppt")
        return antwort if ok else "Das gibt ein Mensch aus dem Team an dich weiter."

    def frage(self, kunde, text):
        self.trace = []
        text = self.eingang(text)
        weg = self.router(text)
        if weg == "mensch":
            return "Wir verbinden dich mit einem Menschen."
        schluessel = text.lower().strip()
        if weg == "faq" and schluessel in self.cache:  # nur allgemeine Fragen
            self.merke("Cache", "Treffer")
            return self.cache[schluessel]
        if weg == "faq":
            fakten = self.suche(text)
            antwort = self.ausgang(self.gateway("klein", fakten))
            if fakten in antwort:  # Notfall-Texte nicht speichern
                self.cache[schluessel] = antwort
            return antwort
        if weg == "bestellung":
            _, b = self.bestellung(kunde, text)
            fakten = f"{b['artikel']}: {b['status']}" if b else "Keine Bestellung gefunden."
            return self.ausgang(self.gateway("klein", fakten))
        return self.ausgang(self.gateway("gross", self.erstattung(kunde, text)))
