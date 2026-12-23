import sys
import unittest
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]

for directory in (PROJECT_ROOT, PROBLEM_DIR):
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))

from a_sorting.sorting_solution import SortingSolution
from b_frequency_counting_with_two_hash_tables.frequency_counting_with_two_hash_tables_solution import (
    FrequencyCountingWithTwoHashTablesSolution,
)
from c_frequency_subtracting_with_one_hash_set.frequency_counting_with_one_hash_set_solution import (
    FrequencySubtractingWithOneHashTableSolution,
)
from d_frequency_subtracting_with_one_array.frequency_subtracting_with_one_array_solution import (
    FrequencySubtractingWithOneArray,
)
from utils.load_test_cases import load_test_cases


class TestValidAnagram(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            s, t = case["input_s"], case["input_t"]
            with self.subTest(name=case["name"], s=s, t=t):
                self.assertIs(solution.isAnagram(s, t), case["expected"])

    def test_sorting(self) -> None:
        self._check_cases(SortingSolution())

    def test_frequency_counting_with_two_hash_tables(self) -> None:
        self._check_cases(FrequencyCountingWithTwoHashTablesSolution())

    def test_frequency_subtracting_with_one_hash_table(self) -> None:
        self._check_cases(FrequencySubtractingWithOneHashTableSolution())

    def test_frequency_subtracting_with_one_array(self) -> None:
        self._check_cases(FrequencySubtractingWithOneArray())


if __name__ == "__main__":
    unittest.main(verbosity=2)
