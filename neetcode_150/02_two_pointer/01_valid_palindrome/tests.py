import sys
import unittest
from importlib import import_module
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
# Multiple problems have an a_brute_force module. Use the full package path.
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.load_test_cases import load_test_cases


class TestValidPalindrome(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            s = case["input"]
            with self.subTest(name=case["name"], s=s):
                self.assertIs(solution.isPalindrome(s), case["expected"])

    def test_brute_force(self) -> None:
        module = import_module(".a_brute_force.brute_force_solution", PROBLEM_PACKAGE)
        self._check_cases(module.BruteForceSolution())

    def test_clean_then_left_right_pointers(self) -> None:
        module = import_module(
            ".b_clean_then_left_right_pointers.clean_then_left_right_pointer_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.CleanThenLeftRightPointerSolution())

    def test_string_reversal_check(self) -> None:
        module = import_module(
            ".c_string_reversal_check.string_reversal_check_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.StringReversalCheckSolution())

    def test_optimal_two_pointer(self) -> None:
        module = import_module(".d_optimal_two_pointer.optimal_two_pointer_solution", PROBLEM_PACKAGE)
        self._check_cases(module.OptimalTwoPointerSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
