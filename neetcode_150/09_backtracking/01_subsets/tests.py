import sys
import unittest
from importlib import import_module
from itertools import combinations
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.load_test_cases import load_test_cases


def normalize(subsets: list[list[int]]) -> list[tuple[int, ...]]:
    # Ignore element order but keep repeated subsets so assertCountEqual can detect them.
    return [tuple(sorted(subset)) for subset in subsets]


class TestSubsets(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_subsets(self, solution, nums, expected) -> None:
        actual = solution.subsets(nums.copy())
        self.assertIsInstance(actual, list)
        self.assertEqual(len(actual), 2 ** len(nums))
        for subset in actual:
            self.assertIsInstance(subset, list)
        self.assertCountEqual(normalize(actual), normalize(expected))

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"], nums=case["input"]):
                self._check_subsets(solution, case["input"], case["expected"])

        # Generate the larger power sets by size to keep the JSON snapshots readable.
        values = [0, -10, 10, -1, 1, 8, -7, 3, 5, -4]
        for length in range(6, 11):
            nums = values[:length]
            with self.subTest(length=length, nums=nums):
                expected = [
                    list(subset)
                    for size in range(length + 1)
                    for subset in combinations(nums, size)
                ]
                self._check_subsets(solution, nums, expected)

    def test_backtracking_include_or_exclude(self) -> None:
        module = import_module(
            ".a_backtracking_include_or_exclude.backtracking_include_or_exclude_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.BacktrackingIncludeOrExcludeSolution())

    def test_backtracking_with_for_loop(self) -> None:
        module = import_module(
            ".b_backtracking_with_for_loop.backtracking_with_for_loop_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.BacktrackingWithForLoopSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
