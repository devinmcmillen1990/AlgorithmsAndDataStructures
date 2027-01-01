import sys
import unittest
from importlib import import_module
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.binary_lifting.binary_lifting import JumpTable

ancestors = import_module(
    "algorithms.binary_lifting.01_kth_ancestor.kth_ancestor"
).ancestors
common_ancestors = import_module(
    "algorithms.binary_lifting.02_lowest_common_ancestor.lowest_common_ancestor"
).common_ancestors
route = import_module(
    "algorithms.binary_lifting.03_relay_routes.relay_routes"
).route


class TestBinaryLifting(unittest.TestCase):
    def test_kth_ancestor(self) -> None:
        self.assertEqual(ancestors([-1, 0, 0, 1], [(3, 2), (3, 3), (2, 0)]), [0, -1, 2])
        self.assertEqual(ancestors([-1], [(0, 10**18)]), [-1])
        self.assertEqual(ancestors([-1, 0], []), [])
        self.assertEqual(ancestors([-1, 0, 1, 2], [(3, 3)]), [0])

    def test_lowest_common_ancestor(self) -> None:
        self.assertEqual(common_ancestors([-1, 0, 0, 1, 1], [(3, 4), (2, 4)]), [1, 0])
        self.assertEqual(common_ancestors([-1, 0, 1], [(2, 0), (1, 1)]), [0, 1])
        with self.assertRaises(ValueError):
            common_ancestors([-1, 2, 1], [])

    def test_relay_routes(self) -> None:
        self.assertEqual(route([1, 2, 3, 4, 2], [(0, 5), (2, 3)]), [2, 2])
        self.assertEqual(route([1, 2, 0], [(0, 10**18), (1, 0)]), [1, 1])
        self.assertEqual(route([0], [(0, 2**60)]), [0])
        self.assertEqual(route([], []), [])

    def test_against_single_steps(self) -> None:
        rng = Random(42)
        for n in range(1, 23):
            links = [rng.randrange(n) for _ in range(n)]
            table = JumpTable(links, 100)
            for start in range(n):
                expected = start
                for k in range(101):
                    self.assertEqual(table.jump(start, k), expected)
                    expected = links[expected]

    def test_invalid_jumps(self) -> None:
        self.assertRaises(ValueError, JumpTable, [1], 1)
        table = JumpTable([0], 4)
        for steps in (-1, 5):
            self.assertRaises(ValueError, table.jump, 0, steps)

    def test_common_ancestor_against_parent_walks(self) -> None:
        rng = Random(12)
        parent = [-1] + [rng.randrange(i) for i in range(1, 50)]
        pairs = [(a, b) for a in range(50) for b in range(50)]
        expected = []
        for a, b in pairs:
            chain = set()
            while a != -1:
                chain.add(a)
                a = parent[a]
            while b not in chain:
                b = parent[b]
            expected.append(b)
        self.assertEqual(common_ancestors(parent, pairs), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
