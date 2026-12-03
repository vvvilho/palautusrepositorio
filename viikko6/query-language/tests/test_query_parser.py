import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from query_parser import _tokenize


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


if __name__ == "__main__":
    unittest.main()
