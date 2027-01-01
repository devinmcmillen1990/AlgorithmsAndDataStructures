import sys
import unittest
from importlib import import_module
from itertools import permutations
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.bitmask_dynamic_programming.bitmask_dynamic_programming import members

assignments = import_module(
    "algorithms.bitmask_dynamic_programming.01_perfect_assignments.perfect_assignments"
).assignments
tour = import_module(
    "algorithms.bitmask_dynamic_programming.02_shortest_tour.shortest_tour"
).tour
trips = import_module(
    "algorithms.bitmask_dynamic_programming.03_freight_elevator.freight_elevator"
).trips


class TestBitmaskDynamicProgramming(unittest.TestCase):
    def test_perfect_assignments(self) -> None:
        self.assertEqual(assignments([[1, 1], [1, 1]]), 2)
        self.assertEqual(assignments([[0, 1], [0, 1]]), 0)
        self.assertEqual(assignments([]), 1)
        self.assertEqual(assignments([[1, 0], [1, 1]]), 1)
        self.assertRaises(ValueError, assignments, [[0, 1]])

    def test_shortest_tour(self) -> None:
        self.assertEqual(tour([[0, 1, 9], [7, 0, 3], [2, 5, 0]]), 6)
        self.assertEqual(tour([[0]]), 0)
        self.assertEqual(tour([[0, 5], [4, 0]]), 9)
        self.assertRaises(ValueError, tour, [])

    def test_freight_elevator(self) -> None:
        self.assertEqual(trips([4, 8, 6, 2], 10), 2)
        self.assertEqual(trips([7, 7, 7], 12), 3)
        self.assertEqual(trips([], 4), 0)
        self.assertEqual(trips([5], 4), -1)
        self.assertEqual(trips([2, 2, 2, 2], 4), 2)

    def test_against_permutations(self) -> None:
        rng = Random(15)
        for n in range(1, 8):
            costs = [[rng.randrange(10) if i != j else 0 for j in range(n)] for i in range(n)]
            routes = [(0, *order, 0) for order in permutations(range(1, n))]
            expected = min(sum(costs[a][b] for a, b in zip(r, r[1:])) for r in routes)
            self.assertEqual(tour(costs), expected)
            matrix = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
            valid = sum(all(matrix[i][p[i]] for i in range(n)) for p in permutations(range(n)))
            self.assertEqual(assignments(matrix), valid)
        self.assertEqual(list(members(0b10110)), [1, 2, 4])
        self.assertRaises(ValueError, list, members(-1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
