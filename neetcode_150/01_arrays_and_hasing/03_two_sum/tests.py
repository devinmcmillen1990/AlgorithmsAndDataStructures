import sys
import unittest
from importlib import import_module
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]

# A full package path keeps Two Sum's a_brute_force module separate from
# the identically named module in Contains Duplicates.
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.load_test_cases import load_test_cases


class TestTwoSum(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            nums, target = case["input_nums"], case["input_target"]
            with self.subTest(name=case["name"], nums=nums, target=target):
                actual = solution.twoSum(nums.copy(), target)
                self.assertEqual(actual, case["expected"])

    def test_brute_force(self) -> None:
        module = import_module(".a_brute_force.brute_force_solution", PROBLEM_PACKAGE)
        self._check_cases(module.BruteForceSolution())

    def test_sorting_and_two_pointers(self) -> None:
        module = import_module(
            ".b_sorting_and_two_pointers.sorting_and_two_pointers_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.SortingAndTwoPointersSolution())

    def test_two_pass_hash_map(self) -> None:
        module = import_module(".c_two_pass_hash_map.two_pass_hash_map_solution", PROBLEM_PACKAGE)
        self._check_cases(module.TwoPassHashMapSolution())

    def test_one_pass_hash_map(self) -> None:
        module = import_module(".d_one_pass_hash_map.one_pass_hash_map_solution", PROBLEM_PACKAGE)
        self._check_cases(module.OnePassHashMapSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
