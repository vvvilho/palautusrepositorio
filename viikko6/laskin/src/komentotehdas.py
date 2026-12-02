from komennot import Erotus, Nollaus, Summa


class Komentotehdas:
    def __init__(self, io):
        self.io = io
        self.komennot = {
            "summa": Summa(io),
            "erotus": Erotus(io),
            "nollaus": Nollaus(io),
        }

    def hae(self, komento):
        return self.komennot[komento]
