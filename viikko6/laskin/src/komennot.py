class Summa:
    def __init__(self, io):
        self._io = io

    def suorita(self):
        self._io.tee_muutos(
            lambda: self._io.sovelluslogiikka.plus(self._io.lue_syote())
        )


class Erotus:
    def __init__(self, io):
        self._io = io

    def suorita(self):
        self._io.tee_muutos(
            lambda: self._io.sovelluslogiikka.miinus(self._io.lue_syote())
        )


class Nollaus:
    def __init__(self, io):
        self._io = io

    def suorita(self):
        self._io.tee_muutos(self._io.sovelluslogiikka.nollaa)
