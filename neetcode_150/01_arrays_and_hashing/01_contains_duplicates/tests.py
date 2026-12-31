import sys
import unittest
from importlib import import_module
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.load_test_cases import load_test_cases


class TestContainsDuplicates(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            nums = case["input"]
            with self.subTest(name=case["name"], nums=nums):
                actual = solution.hasDuplicate(nums.copy())
                self.assertIs(actual, case["expected"])

    def test_brute_force(self) -> None:
        module = import_module(".a_brute_force.brute_force_solution", PROBLEM_PACKAGE)
        self._check_cases(module.BruteForceSolution())

    def test_hash_set(self) -> None:
        module = import_module(".b_hash_set.hash_set_solution", PROBLEM_PACKAGE)
        self._check_cases(module.HashSetSolution())

    def test_hash_set_cardinality(self) -> None:
        module = import_module(
            ".c_hash_set_cardinality.hash_set_cardinality_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.HashSetCardinalitySolution())

    def test_sorting(self) -> None:
        module = import_module(".d_sorting.sorting_solution", PROBLEM_PACKAGE)
        self._check_cases(module.SortingSolution())

    def test_bitmap(self) -> None:
        module = import_module(".e_bitmap.bitmap_solution", PROBLEM_PACKAGE)
        self._check_cases(module.BitmapSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
