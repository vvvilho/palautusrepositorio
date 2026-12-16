from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def _ensimmaisen_pelaajan_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_pelaajan_siirto(self):
        return input("Toisen pelaajan siirto: ")
