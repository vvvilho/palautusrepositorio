from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._tekoaly = TekoalyParannettu(10)

    def _ensimmaisen_pelaajan_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_pelaajan_siirto(self):
        return self._tekoaly.anna_siirto()

    def _nayta_tokan_pelaajan_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")

    def _kierroksen_jalkeen(self, ekan_siirto, tokan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)
