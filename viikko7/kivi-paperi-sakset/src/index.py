import argparse


def pelaa_komentorivilla():
    from peli_tehdas import luo_peli

    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()

        peli = luo_peli(vastaus)
        if peli is None:
            break

        print(
            "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin k, p tai s"
        )
        peli.pelaa()


def main():
    parser = argparse.ArgumentParser(description="Kivi-paperi-sakset")
    parser.add_argument(
        "--cli",
        action="store_true",
        help="käynnistä komentorivipeli web-käyttöliittymän sijaan",
    )
    args = parser.parse_args()

    if args.cli:
        pelaa_komentorivilla()
        return

    from web_server import kaynnista_palvelin

    kaynnista_palvelin()


if __name__ == "__main__":
    main()
