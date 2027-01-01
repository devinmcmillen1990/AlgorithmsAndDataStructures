import sys
import unittest
from importlib import import_module
from itertools import combinations
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.computational_geometry.computational_geometry import squared, cross, hull

fence = import_module(
    "algorithms.computational_geometry.01_enclosing_fence.enclosing_fence"
).fence
closest = import_module(
    "algorithms.computational_geometry.02_closest_pair.closest_pair"
).closest
range_squared = import_module(
    "algorithms.computational_geometry.03_radio_range.radio_range"
).range_squared


class TestComputationalGeometry(unittest.TestCase):
    def test_enclosing_fence(self) -> None:
        self.assertEqual(fence([(2, 0), (1, 0), (0, 1), (0, 0)]), ([(0, 0), (2, 0), (0, 1)], 2))
        self.assertEqual(fence([(1, 1), (1, 1)]), ([(1, 1)], 0))
        self.assertEqual(fence([]), ([], 0))
        self.assertEqual(fence([(0, 0), (1, 1), (2, 2)]), ([(0, 0), (2, 2)], 0))

    def test_closest_pair(self) -> None:
        self.assertEqual(closest([(0, 0), (4, 3), (5, 4), (9, 9)]), 2)
        self.assertEqual(closest([(4, 1), (4, 1)]), 0)
        self.assertRaises(ValueError, closest, [(1, 1)])
        self.assertEqual(closest([(0, 0), (0, 10**20)]), 10**40)

    def test_radio_range(self) -> None:
        self.assertEqual(range_squared([(0, 0), (4, 0), (4, 3), (0, 3), (2, 1)]), 25)
        self.assertEqual(range_squared([(1, 2), (4, 6), (7, 10)]), 100)
        self.assertEqual(range_squared([]), 0)
        self.assertEqual(range_squared([(1, 2)]), 0)

    def test_against_all_pairs(self) -> None:
        rng = Random(204)
        for n in range(2, 45):
            points = [(rng.randint(-100, 100), rng.randint(-100, 100)) for _ in range(n)]
            distances = [squared(a, b) for a, b in combinations(points, 2)]
            self.assertEqual(closest(points), min(distances))
            self.assertEqual(range_squared(points), max(distances))
            boundary = hull(points)
            for i, p in enumerate(boundary):
                self.assertTrue(all(cross(boundary[i - 1], p, v) >= 0 for v in points))


if __name__ == "__main__":
    unittest.main(verbosity=2)
