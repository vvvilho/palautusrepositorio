# Query language

Kyselykielellä voi kuvata pelaajiin kohdistuvia ehtoja yhtenä merkkijonona. `parse` muuntaa merkkijonon matcher-olioksi, jonka `test(player)`-metodi kertoo, vastaako pelaaja kyselyä.

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta, joita yhdistetään pienillä kirjaimilla kirjoitetuilla `and`- ja `or`-operaattoreilla. Sulkeita ei tueta. `and`-operaattorilla on suurempi etusija kuin `or`-operaattorilla.

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = JOUKKUE` | Pelaajan joukkue vastaa annettua tunnusta | `team = PHI` |
| `goals >= KOKONAISLUKU` | Maaleja on vähintään annettu määrä | `goals >= 10` |
| `assists >= KOKONAISLUKU` | Syöttöjä on vähintään annettu määrä | `assists >= 10` |
| `points >= KOKONAISLUKU` | Pisteitä on vähintään annettu määrä | `points >= 50` |
| `goals < KOKONAISLUKU` | Maaleja on vähemmän kuin annettu määrä | `goals < 10` |
| `assists < KOKONAISLUKU` | Syöttöjä on vähemmän kuin annettu määrä | `assists < 10` |
| `points < KOKONAISLUKU` | Pisteitä on vähemmän kuin annettu määrä | `points < 50` |

Vertailuoperaattoreiden ympärillä voi olla välilyöntejä. Kenttien ja operaattorien kirjoitusasu on täsmälleen taulukon mukainen. Joukkueen tunnus muodostuu kirjaimista, numeroista ja alaviivoista. Numeerinen arvo on positiivinen tai nolla oleva kokonaisluku.

### Esimerkki

```python
from query_parser import parse

matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

Koska `and` sitoo vahvemmin kuin `or`, kysely vastaa seuraavaa rakennetta:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

Matcheria voi käyttää esimerkiksi pelaajatilastojen suodatukseen:

```python
for player in stats.matches(matcher):
    print(player)
```

Seuraava kaavio havainnollistaa esimerkin rakennetta. `And`- ja `Or`-solmut ovat olemassa olevia matcher-olioita.

```mermaid
flowchart TD
    O[Or]
    A1[And]
    A2[And]
    O --> A1
    O --> A2
    A1 --> T1[PlaysIn PHI]
    A1 --> H1[HasAtLeast assists 10]
    A1 --> F1[HasFewerThan goals 10]
    A2 --> T2[PlaysIn EDM]
    A2 --> H2[HasAtLeast points 50]
```

## Toteutuksen rakenne

Jäsennin sijaitsee tiedostossa `src/query_parser.py`. Julkinen `parse(query)`-funktio käsittelee kyselyn kolmessa vaiheessa:

1. `_tokenize` jakaa tekstin kentiksi, operaattoreiksi, arvoiksi sekä `and`- ja `or`-sanoiksi. Odottamattomasta merkistä tai tyhjästä kyselystä nostetaan `ValueError`.
2. `_parse_condition` lukee kentän, vertailuoperaattorin ja arvon muodostaman ehdon. Se luo käytössä olevan matcher-luokan: `team = ...` tuottaa `PlaysIn`-olion, numeerinen `>=` tuottaa `HasAtLeast`-olion ja `<` tuottaa `HasFewerThan`-olion.
3. `parse` kokoaa peräkkäiset `and`-ehdot `And`-olioksi ja yhdistää `or`-ryhmät `Or`-olioksi. Tämä rakenne toteuttaa operaattorien etusijajärjestyksen.

`src/matchers.py`-tiedoston luokkia ei muuteta. Ne arvioivat ehtoja `test(player)`-metodilla: `And` vaatii kaikkien aliehtojen täyttymistä ja `Or` vähintään yhden aliehdon täyttymistä. Parserin yksikkötestit ovat tiedostossa `tests/test_query_parser.py`, ja ne voi ajaa projektin uv-ympäristössä komennolla:

```bash
uv run python -m unittest discover -s tests
```

Jäsennyksen vaiheita kuvaava kaavio:

```mermaid
flowchart LR
    Q["Kyselymerkkijono"] --> P["parse(query)"]
    P --> L["_tokenize: tokenit"]
    L --> C["_parse_condition: matcher-ehdot"]
    C --> G["Kokoa and-ryhmät"]
    G --> O["Kokoa or-vaihtoehdot"]
    O --> M["Matcher-olio"]
    M --> T["test(player)"]
    T --> R["True tai False"]
```

Virheellinen tai tuettuja kenttiä ja operaattoreita käyttämätön kysely aiheuttaa `ValueError`-poikkeuksen. Tuettuja kenttiä ovat `team`, `goals`, `assists` ja `points`; esimerkiksi `name = Alex` ei ole tuettu.
