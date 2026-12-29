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


class TestBinarySearch(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            nums, target = case["input_nums"], case["input_target"]
            with self.subTest(name=case["name"], nums=nums, target=target):
                actual = solution.search(nums.copy(), target)
                self.assertIs(type(actual), int)
                self.assertEqual(actual, case["expected"])

    def test_iterative_binary_search(self) -> None:
        module = import_module(
            ".a_iterative_binary_search.iterative_binary_search_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.IterativeBinarySearch())

    def test_recursive_binary_search(self) -> None:
        module = import_module(
            ".b_recursive_binary_search.recursive_binary_search_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.RecursiveBinarySearchSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
