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


def normalize(groups: list[list[str]]) -> list[list[str]]:
    # Either order may vary, but every occurrence of every word must remain.
    return sorted(sorted(group) for group in groups)


class TestGroupAnagrams(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            words = case["input"]
            with self.subTest(name=case["name"], strs=words):
                actual = solution.groupAnagrams(words.copy())
                self.assertIsInstance(actual, list)
                for group in actual:
                    self.assertIsInstance(group, list)
                self.assertEqual(normalize(actual), normalize(case["expected"]))

    def test_brute_force(self) -> None:
        module = import_module(".a_brute_force.brute_force_solution", PROBLEM_PACKAGE)
        self._check_cases(module.Solution())

    def test_sorting_and_hash_table(self) -> None:
        module = import_module(
            ".b_sorting_and_hash_table.sorting_and_hash_table_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.SortingAndHashTableSolution())

    def test_character_frequency_tuple(self) -> None:
        module = import_module(
            ".c_character_frequency_tuple.character_frequency_tuple_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.CharacterFrequencyTupleSolution())

    def test_counter_and_frozen_set(self) -> None:
        module = import_module(
            ".d_counter_and_frozen_set.counter_and_frozen_set_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.CounterAndFrozenSetSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
