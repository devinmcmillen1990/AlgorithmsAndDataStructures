import sys
import unittest
from fractions import Fraction
from importlib import import_module
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.linear_programming.linear_programming import maximize

profit = import_module(
    "algorithms.linear_programming.01_production_mix.production_mix"
).profit
packing = import_module(
    "algorithms.linear_programming.02_fractional_matching.fractional_matching"
).packing
coverage = import_module(
    "algorithms.linear_programming.03_fair_broadcast.fair_broadcast"
).coverage


class TestLinearProgramming(unittest.TestCase):
    def test_production_mix(self) -> None:
        self.assertEqual(profit([3, 2], [[1, 1], [1, 0], [0, 1]], [4, 2, 3]), Fraction(10))
        self.assertEqual(profit([5], [[2]], [3]), Fraction(15, 2))
        self.assertEqual(profit([-1], [[1]], [8]), 0)
        self.assertRaisesRegex(ValueError, "Unbounded", profit, [1], [[0]], [1])

    def test_fractional_matching(self) -> None:
        self.assertEqual(packing(3, [(0, 1), (1, 2), (2, 0)]), Fraction(3, 2))
        self.assertEqual(packing(4, [(0, 1), (2, 3)]), Fraction(2))
        self.assertEqual(packing(3, []), 0)
        self.assertRaises(ValueError, packing, 1, [(0, 0)])

    def test_fair_broadcast(self) -> None:
        self.assertEqual(coverage([[1, 0], [0, 1]], 8), Fraction(4))
        self.assertEqual(coverage([[2, 0], [0, 1]], 1), Fraction(2, 3))
        self.assertEqual(coverage([[2], [0]], 9), 0)
        self.assertEqual(coverage([[3, 2], [4, 1]], 0), 0)

    def test_exact_solution_and_degeneracy(self) -> None:
        value, x = maximize([1, 1], [[2, 1], [1, 2]], [1, 1])
        self.assertEqual(x, [Fraction(1, 3), Fraction(1, 3)])
        self.assertEqual(value, Fraction(2, 3))
        self.assertEqual(maximize([1], [[1], [1]], [0, 0])[0], 0)
        self.assertEqual(maximize([-1], [], []), (0, [0]))
        # A degenerate example where an unsuitable pivot rule can cycle.
        a = [[1, -11, -5, 18], [1, -3, -1, 2], [1, 0, 0, 0]]
        self.assertEqual(maximize([10, -57, -9, -24], a, [0, 0, 1])[0], 1)

    def test_unsupported_models(self) -> None:
        self.assertRaises(ValueError, maximize, [1, 2], [[3]], [3])
        self.assertRaises(ValueError, maximize, [1], [[-1]], [-1])
        self.assertRaises(TypeError, maximize, [1.5], [[1]], [4])

    def test_against_corner_points(self) -> None:
        # The triangle 2x + 3y <= 7 has exactly three candidate corners.
        for x_value in range(-2, 6):
            for y_value in range(-2, 6):
                corners = [Fraction(0), Fraction(7 * x_value, 2), Fraction(7 * y_value, 3)]
                best, (x, y) = maximize([x_value, y_value], [[2, 3]], [7])
                self.assertGreaterEqual(min(x, y), 0)
                self.assertLessEqual(2 * x + 3 * y, 7)
                self.assertEqual(best, x_value * x + y_value * y)
                self.assertEqual(best, max(corners))


if __name__ == "__main__":
    unittest.main(verbosity=2)
