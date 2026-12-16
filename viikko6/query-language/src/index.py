from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, PlaysIn, All, Not, HasFewerThan, Or
from query_parser import parse
from query_builder import QueryBuilder

def main():
    url = "https://studies.cs.helsinki.fi//nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    query = QueryBuilder()

    matcher = parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")

    for player in stats.matches(matcher):
        print(player)

if __name__ == "__main__":
    main()
#moi
