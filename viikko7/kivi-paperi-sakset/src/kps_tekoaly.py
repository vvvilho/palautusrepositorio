from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._tekoaly = Tekoaly()

    def _ensimmaisen_pelaajan_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_pelaajan_siirto(self):
        return self._tekoaly.anna_siirto()

    def _nayta_tokan_pelaajan_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")
