import sys
import unittest
from collections.abc import Callable
from pathlib import Path
from random import Random


HERE = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HERE.parents[1]))

from utils.load_test_cases import load_test_cases
from algorithms.searching.linear_search.search import search as linear_search
from algorithms.searching.binary_search.search import search as binary_search
from algorithms.searching.exponential_search.search import search as exponential_search
from algorithms.searching.interpolation_search.search import search as interpolation_search
from algorithms.searching.jump_search.search import search as jump_search
from algorithms.searching.ternary_search.search import search as ternary_search


class TestSearching(unittest.TestCase):
    cases = load_test_cases(HERE / "test_cases.json")

    def check_implementation(self, search: Callable[[list[int], int], int]) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"]):
                values = case["input"].copy()
                self.assertEqual(search(values, case["target"]), case["expected"])
                self.assertEqual(values, case["input"])

        rng = Random(42)
        for n in (0, 1, 2, 3, 4, 7, 8, 9, 15, 16, 17, 99, 101, 256):
            values = sorted(rng.randint(-30, 30) for _ in range(n))
            for target in range(-32, 33):
                with self.subTest(n=n, target=target):
                    expected = values.index(target) if target in values else -1
                    self.assertEqual(search(values, target), expected)

    def test_linear_search(self) -> None:
        self.check_implementation(linear_search)

    def test_binary_search(self) -> None:
        self.check_implementation(binary_search)

    def test_exponential_search(self) -> None:
        self.check_implementation(exponential_search)

    def test_interpolation_search(self) -> None:
        self.check_implementation(interpolation_search)

    def test_jump_search(self) -> None:
        self.check_implementation(jump_search)

    def test_ternary_search(self) -> None:
        self.check_implementation(ternary_search)

    def test_linear_search_unsorted(self) -> None:
        self.assertEqual(linear_search([4, 9, 1, 9], 9), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
