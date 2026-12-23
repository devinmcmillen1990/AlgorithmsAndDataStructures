import sys
import unittest
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]

for directory in (PROJECT_ROOT, PROBLEM_DIR):
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))

from a_brute_force.brute_force_solution import BruteForceSolution
from b_hash_set.hash_set_solution import HashSetSolution
from c_hash_set_cardinality.hash_set_cardinality_solution import HashSetCardinalitySolution
from d_sorting.sorting_solution import SortingSolution
from e_bitmap.bitmap_solution import BitmapSolution
from utils.load_test_cases import load_test_cases


class TestContainsDuplicates(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "tests_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            nums = case["input"]
            with self.subTest(name=case["name"], nums=nums):
                actual = solution.hasDuplicate(nums.copy())
                self.assertIs(actual, case["expected"])

    def test_brute_force(self) -> None:
        self._check_cases(BruteForceSolution())

    def test_hash_set(self) -> None:
        self._check_cases(HashSetSolution())

    def test_hash_set_cardinality(self) -> None:
        self._check_cases(HashSetCardinalitySolution())

    def test_sorting(self) -> None:
        self._check_cases(SortingSolution())

    def test_bitmap(self) -> None:
        self._check_cases(BitmapSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
