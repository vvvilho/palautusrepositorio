from tuomari import Tuomari


class KiviPaperiSakset:
    def pelaa(self):
        tuomari = Tuomari()

        while not tuomari.peli_paattynyt():
            ekan_siirto = self._ensimmaisen_pelaajan_siirto()
            tokan_siirto = self._toisen_pelaajan_siirto()
            self._nayta_tokan_pelaajan_siirto(tokan_siirto)

            if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
                break

            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)
            self._kierroksen_jalkeen(ekan_siirto, tokan_siirto)

        print("Kiitos!")
        print(tuomari)
        if tuomari.ekan_pisteet >= tuomari.VOITTO_RAJA:
            print("Ensimmäinen pelaaja voitti pelin!")
        elif tuomari.tokan_pisteet >= tuomari.VOITTO_RAJA:
            print("Toinen pelaaja voitti pelin!")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"

    def _nayta_tokan_pelaajan_siirto(self, siirto):
        pass

    def _kierroksen_jalkeen(self, ekan_siirto, tokan_siirto):
        pass

    def _ensimmaisen_pelaajan_siirto(self):
        raise NotImplementedError

    def _toisen_pelaajan_siirto(self):
        raise NotImplementedError
