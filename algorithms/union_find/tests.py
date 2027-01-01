import sys
import unittest
from importlib import import_module
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.union_find.union_find import UnionFind

group_counts = import_module(
    "algorithms.union_find.01_component_counts.component_counts"
).group_counts
minimum_cost = import_module(
    "algorithms.union_find.02_minimum_cable.minimum_cable"
).minimum_cost
crossings = import_module(
    "algorithms.union_find.03_flood_crossings.flood_crossings"
).crossings


class TestUnionFind(unittest.TestCase):
    def test_component_counts(self) -> None:
        self.assertEqual(group_counts(4, [(0, 1), (2, 3), (1, 2), (0, 3)]), [3, 2, 1, 1])
        self.assertEqual(group_counts(1, [(0, 0)]), [1])
        self.assertEqual(group_counts(0, []), [])

    def test_minimum_cable(self) -> None:
        self.assertEqual(minimum_cost(3, [(0, 1, 9), (1, 2, 2), (0, 2, 5)]), 7)
        self.assertEqual(minimum_cost(3, [(0, 2, 1)]), -1)
        self.assertEqual(minimum_cost(1, []), 0)
        self.assertEqual(minimum_cost(2, [(0, 1, 3), (1, 0, 0)]), 0)

    def test_flood_crossings(self) -> None:
        self.assertEqual(crossings(3, [(0, 1, 5), (1, 2, 3)], [(0, 2, 3), (0, 2, 4)]), [True, False])
        self.assertEqual(crossings(2, [], [(0, 0, 9), (0, 1, 0)]), [True, False])
        self.assertEqual(crossings(2, [(0, 1, 3)], [(0, 1, 3)] * 2), [True, True])

    def test_against_relabeling(self) -> None:
        labels = list(range(25))
        groups = UnionFind(25)
        rng = Random(15)
        for _ in range(100):
            a, b = rng.choices(range(25), k=2)
            before, after = labels[b], labels[a]
            self.assertEqual(groups.union(a, b), before != after)
            labels = [after if x == before else x for x in labels]
            self.assertEqual(groups.components, len(set(labels)))
            self.assertEqual(groups.size[groups.find(a)], labels.count(after))
        self.assertRaises(IndexError, groups.find, -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
