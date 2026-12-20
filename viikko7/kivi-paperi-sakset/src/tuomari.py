
# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTOON_TARVITTAVAT = 3
    VAADITTU_JOHTO = 2

    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1

    def peli_paattynyt(self):
        johtajan_pisteet = max(self.ekan_pisteet, self.tokan_pisteet)
        johto = abs(self.ekan_pisteet - self.tokan_pisteet)

        return johtajan_pisteet >= self.VOITTOON_TARVITTAVAT and johto >= self.VAADITTU_JOHTO

    def voittaja(self):
        """Palauttaa 1 tai 2, jos peli on päättynyt, muuten None."""
        if not self.peli_paattynyt():
            return None

        return 1 if self.ekan_pisteet > self.tokan_pisteet else 2

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False
