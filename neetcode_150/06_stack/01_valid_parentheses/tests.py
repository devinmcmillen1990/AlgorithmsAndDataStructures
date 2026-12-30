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


class TestValidParentheses(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"], s=case["input"]):
                self.assertIs(solution.isValid(case["input"]), case["expected"])

        # Check both extremes of nesting at the 10,000-character limit.
        with self.subTest(name="maximum_nesting"):
            self.assertIs(solution.isValid("(" * 5000 + ")" * 5000), True)
        with self.subTest(name="mismatch_at_last_character"):
            self.assertIs(solution.isValid("[]" * 4999 + "(}"), False)

    def test_brute_force_string_replacement(self) -> None:
        module = import_module(
            ".a_brute_force_string_replacement.brute_force_string_replacement_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.BruteForceStringReplacementSolution())

    def test_stack_and_character_map(self) -> None:
        module = import_module(
            ".b_stack_and_character_map.stack_and_character_map_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.StackAndCharacterMapSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
