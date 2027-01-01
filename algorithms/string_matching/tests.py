import sys
import unittest
from importlib import import_module
from itertools import product
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.string_matching.string_matching import DictionaryMatcher

occurrences = import_module(
    "algorithms.string_matching.01_overlapping_matches.overlapping_matches"
).occurrences
positions = import_module(
    "algorithms.string_matching.02_dictionary_positions.dictionary_positions"
).positions
decode = import_module(
    "algorithms.string_matching.03_radio_transcript.radio_transcript"
).decode


class TestStringMatching(unittest.TestCase):
    def test_overlapping_matches(self) -> None:
        self.assertEqual(occurrences("ababa", "aba"), [0, 2])
        self.assertEqual(occurrences("aaaa", "aa"), [0, 1, 2])
        self.assertEqual(occurrences("abc", "abcd"), [])
        self.assertRaises(ValueError, occurrences, "text", "")

    def test_dictionary_positions(self) -> None:
        self.assertEqual(positions("ushers", ["he", "she", "hers"]), [[2], [1], [2]])
        self.assertEqual(positions("a-a", ["a", "aa", "a"]), [[0, 2], [], [0, 2]])
        self.assertEqual(positions("", ["a"]), [[]])
        self.assertEqual(positions("abc", []), [])

    def test_radio_transcript(self) -> None:
        self.assertEqual(decode("aaaa", ["a", "aa"]), 2)
        self.assertEqual(decode("signal", ["sig", "all"]), -1)
        self.assertEqual(decode("", []), 0)
        self.assertEqual(decode("abcd", ["abc", "ab", "cd"]), 2)

    def test_against_direct_comparison(self) -> None:
        words = ["a", "b", "ab", "ba", "aaa", "aba", "bb"]
        for length in range(7):
            for letters in product("ab", repeat=length):
                text = "".join(letters)
                expected = [[i for i in range(length) if text.startswith(w, i)] for w in words]
                self.assertEqual(positions(text, words), expected)
                self.assertEqual([occurrences(text, w) for w in words], expected)
        for invalid in ("", "ABC"):
            self.assertRaises(ValueError, DictionaryMatcher, [invalid])


if __name__ == "__main__":
    unittest.main(verbosity=2)
