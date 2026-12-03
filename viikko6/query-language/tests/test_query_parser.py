import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from player import Player
from query_parser import _parse_condition, _tokenize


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


if __name__ == "__main__":
    unittest.main()
