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


class TestBestTimeToBuyStock(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            prices = case["input"]
            with self.subTest(name=case["name"], prices=prices):
                actual = solution.maxProfit(prices.copy())
                self.assertIs(type(actual), int)
                self.assertEqual(actual, case["expected"])

    def test_brute_force(self) -> None:
        module = import_module(".a_brute_force.brute_force_solution", PROBLEM_PACKAGE)
        self._check_cases(module.BruteForceSolution())

    def test_suffix_max_array(self) -> None:
        module = import_module(".b_suffix_max_array.suffix_max_array_solution", PROBLEM_PACKAGE)
        self._check_cases(module.SuffixMaxArraySolution())

    def test_two_pointers(self) -> None:
        module = import_module(".c_two_pointers.two_pointers_solution", PROBLEM_PACKAGE)
        self._check_cases(module.TwoPointerSolution())

    def test_greedy_running_minimum(self) -> None:
        module = import_module(
            ".d_greedy_running_minimum.greedy_running_minimum_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.GreedyRunningMinimumSolution())

    def test_kadanes_algorithm(self) -> None:
        module = import_module(
            ".e_kadanes_algorithms.kadanes_algorithm_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.KadanesAlgorithmSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
