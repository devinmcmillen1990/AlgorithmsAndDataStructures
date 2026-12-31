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


class TestKthLargestElementInStream(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_stream(self, solution_class, k, nums, additions, expected) -> None:
        self.assertEqual(len(additions), len(expected))
        stream = solution_class(k, nums.copy())
        for step, (value, answer) in enumerate(zip(additions, expected), start=1):
            actual = stream.add(value)
            message = f"Step {step}, add({value}), k={k}"
            self.assertIs(type(actual), int, message)
            self.assertEqual(actual, answer, message)

    def _check_cases(self, solution_class) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"]):
                self._check_stream(
                    solution_class,
                    case["input_k"],
                    case["input_nums"],
                    case["input_additions"],
                    case["expected"],
                )

        with self.subTest(name="maximum_rank_and_initial_length"):
            self._check_stream(
                solution_class,
                k=1000,
                nums=list(range(-1000, 0)),
                additions=[-1000, 0, 1, 1000, -1000],
                expected=[-1000, -999, -998, -997, -997],
            )

        with self.subTest(name="maximum_number_of_additions"):
            k = 1000
            nums = [-1000] * (k - 1)
            additions = [i // 10 for i in range(10000)]
            # The stream is sorted and starts with k - 1 values. The kth largest
            # starts at index 0 on the first add and advances one index per call.
            expected = (nums + additions)[:len(additions)]
            self._check_stream(solution_class, k, nums, additions, expected)

        with self.subTest(name="independent_streams"):
            nums = [4, 7]
            largest = solution_class(1, nums)
            second_largest = solution_class(2, nums)
            self.assertEqual(largest.add(10), 10)
            self.assertEqual(second_largest.add(6), 6)
            self.assertEqual(largest.add(-1), 10)
            self.assertEqual(second_largest.add(8), 7)
            self.assertEqual(nums, [4, 7])

    def test_brute_force_sorting(self) -> None:
        module = import_module(
            ".a_brute_force_sorting.brute_force_sorting_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.BruteForceSortingSolution)

    def test_min_heap_of_size_k(self) -> None:
        module = import_module(
            ".b_min_heap_of_size_k.min_heap_of_size_k_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.MinHeapOfSizeKSolution)

    def test_min_heap_optimized(self) -> None:
        module = import_module(
            ".c_min_heap_optimized.min_heap_optimized_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.MinHeapOptimizedSolution)


if __name__ == "__main__":
    unittest.main(verbosity=2)
