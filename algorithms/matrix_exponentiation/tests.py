"""Run the shared arithmetic tests and every example suite from one command."""

import sys
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HERE.parents[1]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


class TestMultiply(unittest.TestCase):
    def test_rectangular_product(self) -> None:
        left = [[1, 2, 3], [4, 5, 6]]
        right = [[7, 8], [9, 10], [11, 12]]
        self.assertEqual(multiply(left, right), [[58, 64], [139, 154]])

    def test_row_times_column(self) -> None:
        self.assertEqual(multiply([[1, -2, 3]], [[4], [5], [6]]), [[12]])

    def test_column_times_row(self) -> None:
        self.assertEqual(multiply([[2], [3]], [[4, 5]]), [[8, 10], [12, 15]])

    def test_identity_on_either_side(self) -> None:
        matrix = [[1, 2], [3, 4]]
        identity = [[1, 0], [0, 1]]
        self.assertEqual(multiply(matrix, identity), matrix)
        self.assertEqual(multiply(identity, matrix), matrix)

    def test_incompatible_dimensions(self) -> None:
        # The extra entry of the left row must never be silently discarded.
        with self.assertRaises(ValueError):
            multiply([[1, 2, 3]], [[4], [5]])

    def test_empty_or_ragged_operand(self) -> None:
        for bad in ([], [[]], [[1], [2, 3]], [[1, 2], []]):
            with self.subTest(matrix=bad):
                self.assertRaises(ValueError, multiply, bad, [[1]])
                self.assertRaises(ValueError, multiply, [[1]], bad)
                self.assertRaises(ValueError, matrix_power, bad, 0)

    def test_invalid_rows_or_entries(self) -> None:
        for bad in (None, [1, 2], ["12"], [[None]], [["3"]], [[True]]):
            with self.subTest(matrix=bad):
                self.assertRaises(TypeError, multiply, bad, [[1]])
                self.assertRaises(TypeError, multiply, [[1]], bad)
                self.assertRaises(TypeError, matrix_power, bad, 0)


class TestMatrixPower(unittest.TestCase):
    def test_exponent_zero_is_identity(self) -> None:
        matrix = [[2, 3, 4], [1, 0, 1], [0, 0, 0]]
        self.assertEqual(matrix_power(matrix, 0), [[1, 0, 0], [0, 1, 0], [0, 0, 1]])

    def test_first_power_is_an_independent_copy(self) -> None:
        matrix = [[1, 2], [3, 4]]
        result = matrix_power(matrix, 1)
        self.assertEqual(result, matrix)
        result[0][0] = 99
        self.assertEqual(matrix, [[1, 2], [3, 4]])

    def test_even_and_odd_powers(self) -> None:
        matrix = [[1, 1], [1, 0]]
        self.assertEqual(matrix_power(matrix, 6), [[13, 8], [8, 5]])
        self.assertEqual(matrix_power(matrix, 13), [[377, 233], [233, 144]])
        self.assertEqual(matrix, [[1, 1], [1, 0]])

    def test_single_entry_and_fractional_entries(self) -> None:
        self.assertEqual(matrix_power([[-2]], 5), [[-32]])
        self.assertEqual(matrix_power([[0.5, 0.0], [0.0, 2.0]], 3), [[0.125, 0], [0, 8]])

    def test_large_exponent(self) -> None:
        # Each multiplication by this matrix increases its top-right entry by one.
        self.assertEqual(matrix_power([[1, 1], [0, 1]], 100_000), [[1, 100_000], [0, 1]])

    def test_nonsquare_even_at_zero(self) -> None:
        for n in (0, 1, 3):
            with self.subTest(n=n):
                self.assertRaises(ValueError, matrix_power, [[1, 2]], n)

    def test_invalid_exponents(self) -> None:
        self.assertRaises(ValueError, matrix_power, [[1]], -1)
        for n in (True, 1.5, "2", None):
            with self.subTest(n=n):
                self.assertRaises(TypeError, matrix_power, [[1]], n)


def load_tests(loader, tests, pattern):
    """Include the numbered example folders without requiring package boilerplate."""
    for path in sorted(HERE.glob("*/tests.py")):
        module = f"algorithms.matrix_exponentiation.{path.parent.name}.tests"
        tests.addTests(loader.loadTestsFromName(module))
    return tests


if __name__ == "__main__":
    unittest.main(verbosity=2)
