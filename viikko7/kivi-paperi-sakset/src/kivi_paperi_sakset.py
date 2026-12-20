from tuomari import Tuomari

SALLITUT_SIIRROT = ("k", "p", "s")


class KiviPaperiSakset:
    def __init__(self):
        self.tuomari = Tuomari()

    def pelaa(self):
        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(self.tuomari)

            if self.tuomari.peli_paattynyt():
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(self.tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        """Pelaa yhden kierroksen (web-käyttöliittymä).

        Jos toista siirtoa ei anneta, se pyydetään pelityypiltä (tekoäly).
        Palauttaa toisen pelaajan siirron tai None, jos siirto oli virheellinen.
        """
        if self.tuomari.peli_paattynyt() or not self._onko_ok_siirto(ekan_siirto):
            return None

        if tokan_siirto is None:
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(tokan_siirto):
            return None

        self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return tokan_siirto

    @property
    def kaksinpeli(self):
        return False

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # aliluokat määrittelevät, miten toinen siirto saadaan
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto in SALLITUT_SIIRROT
