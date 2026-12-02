from tkinter import ttk, constants, StringVar
from komentotehdas import Komentotehdas


class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._root = root
        self._historia = []
        self._komentotehdas = Komentotehdas(self)

    def lue_syote(self):
        return int(self._syote_kentta.get())

    @property
    def sovelluslogiikka(self):
        return self._sovelluslogiikka


    def kaynnista(self):
        self._arvo_var = StringVar()
        self._arvo_var.set(self._sovelluslogiikka.arvo())
        self._syote_kentta = ttk.Entry(master=self._root)

        tulos_teksti = ttk.Label(textvariable=self._arvo_var)

        summa_painike = ttk.Button(
            master=self._root,
            text="Summa",
            command=lambda: self._komentotehdas.hae("summa").suorita()
        )

        erotus_painike = ttk.Button(
            master=self._root,
            text="Erotus",
            command=lambda: self._komentotehdas.hae("erotus").suorita()
        )

        self._nollaus_painike = ttk.Button(
            master=self._root,
            text="Nollaus",
            state=constants.DISABLED,
            command=lambda: self._komentotehdas.hae("nollaus").suorita()
        )

        self._kumoa_painike = ttk.Button(
            master=self._root,
            text="Kumoa",
            state=constants.DISABLED,
            command=self._kumoa
        )

        tulos_teksti.grid(columnspan=4)
        self._syote_kentta.grid(columnspan=4, sticky=(constants.E, constants.W))
        summa_painike.grid(row=2, column=0)
        erotus_painike.grid(row=2, column=1)
        self._nollaus_painike.grid(row=2, column=2)
        self._kumoa_painike.grid(row=2, column=3)

    def tee_muutos(self, muutos):
        self._historia.append(self._sovelluslogiikka.arvo())
        muutos()
        self._paivita_nakyma()

    def _kumoa(self):
        if self._historia:
            self._sovelluslogiikka.aseta_arvo(self._historia.pop())
        self._paivita_nakyma()

    def _paivita_nakyma(self):
        nykyinen_arvo = self._sovelluslogiikka.arvo()
        self._nollaus_painike["state"] = (
            constants.DISABLED if nykyinen_arvo == 0 else constants.NORMAL
        )
        self._kumoa_painike["state"] = (
            constants.DISABLED if not self._historia else constants.NORMAL
        )

        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(nykyinen_arvo)
