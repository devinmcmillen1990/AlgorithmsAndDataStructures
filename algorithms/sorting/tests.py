import sys
import unittest
from collections.abc import Callable
from itertools import product
from pathlib import Path
from random import Random


HERE = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HERE.parents[1]))

from utils.load_test_cases import load_test_cases
from algorithms.sorting.bubble_sort.sort import sort as bubble_sort
from algorithms.sorting.insertion_sort.sort import sort as insertion_sort
from algorithms.sorting.selection_sort.sort import sort as selection_sort
from algorithms.sorting.heap_sort.sort import sort as heap_sort
from algorithms.sorting.merge_sort.sort import sort as merge_sort
from algorithms.sorting.quick_sort.sort import sort as quick_sort
from algorithms.sorting.counting_sort.sort import sort as counting_sort


class TestSorting(unittest.TestCase):
    cases = load_test_cases(HERE / "test_cases.json")

    def check_implementation(self, sort: Callable[[list[int]], list[int]]) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"]):
                values = case["input"].copy()
                self.assertIs(sort(values), values)
                self.assertEqual(values, case["expected"])

        # Exhaust the short runs of ties and compare longer cases to an independent oracle.
        for length in range(7):
            for row in product((-1, 0, 1), repeat=length):
                with self.subTest(row=row):
                    self.assertEqual(sort(list(row)), sorted(row))
        rng = Random(42)
        for length in (7, 15, 16, 17, 61, 128, 257):
            for bound in (3, 100, 10**30):
                values = [rng.randint(-bound, bound) for _ in range(length)]
                with self.subTest(length=length, bound=bound):
                    expected = sorted(values)
                    sort(values)
                    self.assertEqual(values, expected)

    def test_bubble_sort(self) -> None:
        self.check_implementation(bubble_sort)

    def test_insertion_sort(self) -> None:
        self.check_implementation(insertion_sort)

    def test_selection_sort(self) -> None:
        self.check_implementation(selection_sort)

    def test_heap_sort(self) -> None:
        self.check_implementation(heap_sort)

    def test_merge_sort(self) -> None:
        self.check_implementation(merge_sort)

    def test_quick_sort(self) -> None:
        self.check_implementation(quick_sort)

    def test_counting_sort(self) -> None:
        self.check_implementation(counting_sort)

    def test_quick_sort_long_runs(self) -> None:
        for values in (list(range(5000)), [3] * 5000):
            expected = sorted(values)
            self.assertEqual(quick_sort(values), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
