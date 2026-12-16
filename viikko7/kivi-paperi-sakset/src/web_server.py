"""Flask-reitit selainpohjaiselle kivi-paperi-sakset-pelille."""

import secrets
from uuid import uuid4

from flask import Flask, redirect, render_template, request, session, url_for

from peli_tehdas import luo_peli
from tuomari import Tuomari


app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)

SIIRROT = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
PELIMUODOT = {
    "a": "Ihminen vastaan ihminen",
    "b": "Tekoäly",
    "c": "Parannettu tekoäly",
}
PELIT = {}


class PeliIstunto:
    """Yhden selaimen pelitila palvelimen muistissa."""

    def __init__(self, muoto, pelaaja_1, pelaaja_2):
        self.muoto = muoto
        self.pelaaja_1 = pelaaja_1
        self.pelaaja_2 = pelaaja_2
        self.peli = luo_peli(muoto)
        self.tuomari = Tuomari()
        self.kierrokset = []
        self.pelaajan_1_siirto = None

    @property
    def paattynyt(self):
        return self.tuomari.peli_paattynyt()


def nykyinen_peli():
    peli_id = session.get("peli_id")
    if peli_id is None or peli_id not in PELIT:
        return None
    return PELIT[peli_id]


@app.get("/")
def etusivu():
    peli = nykyinen_peli()
    return render_template(
        "index.html",
        pelimuodot=PELIMUODOT,
        peli=peli,
        peli_id=session.get("peli_id"),
        virhe=None,
    )


@app.post("/uusi-peli")
def uusi_peli():
    muoto = request.form.get("muoto")
    if muoto not in PELIMUODOT:
        return render_template(
            "index.html",
            pelimuodot=PELIMUODOT,
            peli=None,
            peli_id=None,
            virhe="Valitse tarjolla oleva pelimuoto.",
        ), 400

    pelaaja_1 = request.form.get("pelaaja_1", "").strip()[:24]
    pelaaja_2 = request.form.get("pelaaja_2", "").strip()[:24]
    if not pelaaja_1:
        pelaaja_1 = "Pelaaja 1" if muoto == "a" else "Sinä"
    if not pelaaja_2:
        pelaaja_2 = "Pelaaja 2" if muoto == "a" else PELIMUODOT[muoto]
    if muoto != "a":
        pelaaja_2 = PELIMUODOT[muoto]

    peli_id = uuid4().hex
    PELIT[peli_id] = PeliIstunto(muoto, pelaaja_1, pelaaja_2)
    session["peli_id"] = peli_id
    return redirect(url_for("etusivu"))


@app.post("/pelaa")
def pelaa_kierros():
    peli = nykyinen_peli()
    if peli is None:
        return redirect(url_for("etusivu"))
    if peli.paattynyt:
        return redirect(url_for("etusivu"))

    siirto = request.form.get("siirto")
    if not peli.peli._onko_ok_siirto(siirto):
        return _nayta_virhe("Valitse siirroksi kivi, paperi tai sakset.", peli), 400

    if peli.muoto == "a":
        if peli.pelaajan_1_siirto is None:
            peli.pelaajan_1_siirto = siirto
            return redirect(url_for("etusivu"))
        eka = peli.pelaajan_1_siirto
        toka = siirto
        peli.pelaajan_1_siirto = None
    else:
        eka = siirto
        toka = peli.peli._toisen_pelaajan_siirto()

    ennen = (
        peli.tuomari.ekan_pisteet,
        peli.tuomari.tokan_pisteet,
        peli.tuomari.tasapelit,
    )
    peli.tuomari.kirjaa_siirto(eka, toka)
    jalkeen = (
        peli.tuomari.ekan_pisteet,
        peli.tuomari.tokan_pisteet,
        peli.tuomari.tasapelit,
    )
    if jalkeen[2] > ennen[2]:
        tulos = "Tasapeli"
    elif jalkeen[0] > ennen[0]:
        tulos = f"{peli.pelaaja_1} voitti"
    else:
        tulos = f"{peli.pelaaja_2} voitti"

    peli.kierrokset.append({
        "player_label": SIIRROT[eka],
        "opponent_label": SIIRROT[toka],
        "result": tulos,
        "winner": "draw" if jalkeen[2] > ennen[2] else "player" if jalkeen[0] > ennen[0] else "opponent",
    })
    if peli.muoto == "c":
        peli.peli._kierroksen_jalkeen(eka, toka)
    return redirect(url_for("etusivu"))


@app.post("/lopeta")
def lopeta_peli():
    peli_id = session.pop("peli_id", None)
    if peli_id is not None:
        PELIT.pop(peli_id, None)
    return redirect(url_for("etusivu"))


def _nayta_virhe(virhe, peli):
    peli_id = session.get("peli_id")
    return render_template(
        "index.html",
        pelimuodot=PELIMUODOT,
        peli=peli,
        peli_id=peli_id,
        virhe=virhe,
    )


def kaynnista_palvelin():
    # Debug-uudelleenlataaja käynnistää lapsiprosesseja ja tekee pysäyttämisestä
    # hämmentävää; kehityspalvelin toimii yhdellä prosessilla.
    app.run(host="127.0.0.1", port=8000, debug=False, use_reloader=False)


if __name__ == "__main__":
    kaynnista_palvelin()
