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


class TestValidAnagram(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            s, t = case["input_s"], case["input_t"]
            with self.subTest(name=case["name"], s=s, t=t):
                self.assertIs(solution.isAnagram(s, t), case["expected"])

    def test_sorting(self) -> None:
        module = import_module(".a_sorting.sorting_solution", PROBLEM_PACKAGE)
        self._check_cases(module.SortingSolution())

    def test_frequency_counting_with_two_hash_tables(self) -> None:
        module = import_module(
            ".b_frequency_counting_with_two_hash_tables.frequency_counting_with_two_hash_tables_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.FrequencyCountingWithTwoHashTablesSolution())

    def test_frequency_subtracting_with_one_hash_table(self) -> None:
        module = import_module(
            ".c_frequency_subtracting_with_one_hash_set.frequency_counting_with_one_hash_set_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.FrequencySubtractingWithOneHashTableSolution())

    def test_frequency_subtracting_with_one_array(self) -> None:
        module = import_module(
            ".d_frequency_subtracting_with_one_array.frequency_subtracting_with_one_array_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.FrequencySubtractingWithOneArray())


if __name__ == "__main__":
    unittest.main(verbosity=2)
