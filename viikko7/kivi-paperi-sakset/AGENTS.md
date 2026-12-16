# Kivi-paperi-sakset

- Tämä on `uv`-projekti; käytä komentoja projektihakemistosta. Python-vaatimus on 3.14+ (`.python-version`, `pyproject.toml`). Asenna riippuvuudet komennolla `uv sync`. Käynnistä Flask-web-sovellus komennolla `uv run python src/index.py` (http://127.0.0.1:8000); komentorivipeli käynnistyy lipulla `--cli`.
- Hyödynnä olemassa olevia luokkia ja moduuleja mahdollisimman paljon. Älä toteuta pelilogiikkaa uudelleen: yhteinen pelisilmukka on `KiviPaperiSakset`-luokassa, pisteytys `Tuomari`-luokassa ja pelimuodot `peli_tehdas.py`-tehtaassa.
- Käynnistys ja pelimuodon valinta kulkevat `src/index.py` → `peli_tehdas.luo_peli`; tekoälyjen toiminta on moduuleissa `tekoaly.py` ja `tekoaly_parannettu.py`.
- Web-käyttöliittymän Jinja-pohja on `src/templates/`-hakemistossa, Flask-reitit ja pelisessiot ovat `src/web_server.py`-moduulissa ja tyylit `src/static/`-hakemistossa. Käyttöliittymä ei käytä JavaScriptiä; pelisessiot säilyvät palvelimen muistissa.
