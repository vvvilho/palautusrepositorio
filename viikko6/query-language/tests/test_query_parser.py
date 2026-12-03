import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from player import Player
from query_parser import _parse_condition, _tokenize, parse


class TokenizeTests(unittest.TestCase):
    def test_splits_conditions_and_boolean_operators(self):
        self.assertEqual(
            _tokenize("team = PHI and assists >= 10 and goals < 10 or team = EDM"),
            [
                "team", "=", "PHI", "and", "assists", ">=", "10", "and",
                "goals", "<", "10", "or", "team", "=", "EDM",
            ],
        )

    def test_rejects_unexpected_characters(self):
        with self.assertRaises(ValueError):
            _tokenize("team = PHI & goals < 10")


class ParseConditionTests(unittest.TestCase):
    def test_parses_team_condition(self):
        matcher, next_position = _parse_condition(["team", "=", "PHI", "and"], 0)

        self.assertTrue(matcher.test(Player("Player", "PHI", 0, 0)))
        self.assertFalse(matcher.test(Player("Player", "EDM", 0, 0)))
        self.assertEqual(next_position, 3)

    def test_parses_numeric_conditions(self):
        player = Player("Player", "PHI", 9, 10)
        at_least, _ = _parse_condition(["assists", ">=", "10"], 0)
        fewer_than, _ = _parse_condition(["goals", "<", "10"], 0)

        self.assertTrue(at_least.test(player))
        self.assertTrue(fewer_than.test(player))

    def test_rejects_unsupported_condition(self):
        with self.assertRaises(ValueError):
            _parse_condition(["team", ">=", "10"], 0)


class ParseQueryTests(unittest.TestCase):
    def test_parses_requested_query(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )
        phi_player = Player("PHI player", "PHI", 9, 10)
        edm_player = Player("EDM player", "EDM", 30, 20)
        other_player = Player("Other player", "BOS", 30, 30)

        self.assertTrue(matcher.test(phi_player))
        self.assertTrue(matcher.test(edm_player))
        self.assertFalse(matcher.test(other_player))

    def test_and_has_precedence_over_or(self):
        matcher = parse("team = PHI or team = EDM and points >= 50")

        self.assertTrue(matcher.test(Player("PHI", "PHI", 0, 0)))
        self.assertFalse(matcher.test(Player("EDM", "EDM", 20, 20)))

    def test_rejects_empty_and_incomplete_queries(self):
        for query in ("", "   ", "team = PHI and", "or team = PHI"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_rejects_unknown_fields(self):
        with self.assertRaises(ValueError):
            parse("name = Player")


if __name__ == "__main__":
    unittest.main()
