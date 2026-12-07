class Komento:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._edellinen_arvo = 0

    def _tallenna_edellinen_arvo(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)


class Summa(Komento):
    def __init__(self, sovelluslogiikka, operandi):
        super().__init__(sovelluslogiikka)
        self._operandi = operandi

    def suorita(self):
        self._tallenna_edellinen_arvo()
        self._sovelluslogiikka.plus(self._operandi)


class Erotus(Komento):
    def __init__(self, sovelluslogiikka, operandi):
        super().__init__(sovelluslogiikka)
        self._operandi = operandi

    def suorita(self):
        self._tallenna_edellinen_arvo()
        self._sovelluslogiikka.miinus(self._operandi)


class Nollaus(Komento):
    def suorita(self):
        self._tallenna_edellinen_arvo()
        self._sovelluslogiikka.nollaa()
