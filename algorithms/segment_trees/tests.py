import sys
import unittest
from importlib import import_module
from operator import add
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.segment_trees.segment_trees import SegmentTree

sums = import_module(
    "algorithms.segment_trees.01_mutable_range_sum.mutable_range_sum"
).sums
pipeline = import_module(
    "algorithms.segment_trees.02_affine_pipeline.affine_pipeline"
).pipeline
book = import_module(
    "algorithms.segment_trees.03_hotel_bookings.hotel_bookings"
).book


class TestSegmentTrees(unittest.TestCase):
    def test_mutable_range_sum(self) -> None:
        self.assertEqual(sums([2, 3, 7, 4], [("sum", 1, 4), ("set", 2, 1), ("sum", 0, 4)]), [14, 10])
        self.assertEqual(sums([], [("sum", 0, 0)]), [0])
        self.assertEqual(sums([-2], [("set", 0, -7), ("sum", 0, 1)]), [-7])

    def test_affine_pipeline(self) -> None:
        self.assertEqual(pipeline([(2, 0), (1, 1)], [("run", 0, 2, 3)]), [7])
        self.assertEqual(pipeline([(1, 0)], [("set", 0, 3, 1), ("run", 0, 1, 2)]), [7])
        self.assertEqual(pipeline([], [("run", 0, 0, -1)]), [1_000_000_006])

    def test_hotel_bookings(self) -> None:
        self.assertEqual(book([3, 5, 2], [2, 3, 3, 1]), [0, 1, -1, 0])
        self.assertEqual(book([0, 8], [8, 1]), [1, -1])
        self.assertEqual(book([], [2]), [-1])
        self.assertRaises(ValueError, book, [2], [0])

    def test_interval_order_and_updates(self) -> None:
        rng = Random(24)
        for n in range(19):
            values = list("abcdefghijklmnopqr"[:n])
            tree = SegmentTree(values, add, "")
            for _ in range(30):
                if n:
                    i = rng.randrange(n)
                    values[i] = rng.choice("xyz")
                    tree.set(i, values[i])
                a, b = sorted(rng.choices(range(n + 1), k=2))
                self.assertEqual(tree.query(a, b), "".join(values[a:b]))

    def test_bounds(self) -> None:
        tree = SegmentTree(["A", "B"], add, "")
        self.assertRaises(IndexError, tree.query, 1, 0)
        self.assertRaises(IndexError, tree.query, 0, 3)
        self.assertRaises(IndexError, tree.set, -1, "Z")
        self.assertRaises(IndexError, tree.set, 2, "Z")

    def test_against_direct_evaluation(self) -> None:
        rng = Random(81)
        stages = [(i, i + 2) for i in range(17)]
        current = stages.copy()
        commands = []
        expected = []
        for _ in range(100):
            index = rng.randrange(len(current))
            current[index] = (rng.randrange(-5, 7), rng.randrange(1000))
            commands.append(("set", index, *current[index]))
            left, right = sorted(rng.choices(range(len(current) + 1), k=2))
            x = rng.randrange(-10, 10)
            commands.append(("run", left, right, x))
            for a, b in current[left:right]:
                x = (a * x + b) % 1_000_000_007
            # Even an empty pipeline returns the input in the modular domain.
            expected.append(x % 1_000_000_007)
        self.assertEqual(pipeline(stages, commands), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
