import sys
import unittest
from importlib import import_module
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.centroid_decomposition.centroid_decomposition import decompose

nearest = import_module(
    "algorithms.centroid_decomposition.01_nearest_beacon.nearest_beacon"
).nearest
pair_count = import_module(
    "algorithms.centroid_decomposition.02_pairs_at_distance.pairs_at_distance"
).pair_count
deliveries = import_module(
    "algorithms.centroid_decomposition.03_delivery_depots.delivery_depots"
).deliveries


class TestCentroidDecomposition(unittest.TestCase):
    def test_nearest_beacon(self) -> None:
        self.assertEqual(nearest(3, [(0, 1), (1, 2)], [("ask", 0), ("on", 2), ("ask", 0)]), [-1, 2])
        self.assertEqual(nearest(1, [], [("on", 0), ("ask", 0)]), [0])
        self.assertEqual(nearest(2, [(0, 1)], [("on", 1), ("on", 1), ("ask", 0)]), [1])

    def test_pairs_at_distance(self) -> None:
        self.assertEqual(pair_count(4, [(0, 1), (1, 2), (2, 3)], 2), 2)
        self.assertEqual(pair_count(4, [(0, 1), (0, 2), (0, 3)], 2), 3)
        self.assertEqual(pair_count(1, [], 0), 0)
        self.assertEqual(pair_count(2, [(0, 1)], 2), 0)

    def test_delivery_depots(self) -> None:
        self.assertEqual(deliveries(3, [(0, 1), (1, 2)], [(0, 2), (1, 2)]), [2, 3])
        self.assertEqual(deliveries(2, [(0, 1)], [(1, 1), (1, 0)]), [0, 1])
        self.assertEqual(deliveries(1, [], [(0, 0)]), [0])

    def test_against_tree_walks(self) -> None:
        rng = Random(99)
        for n in range(1, 24):
            edges = [(i, rng.randrange(i)) for i in range(1, n)]
            graph = [[] for _ in range(n)]
            for a, b in edges:
                graph[a].append(b)
                graph[b].append(a)
            distances = []
            for v in range(n):
                dist = [-1] * n
                dist[v] = 0
                order = [v]
                for u in order:
                    for w in graph[u]:
                        if dist[w] < 0:
                            dist[w] = dist[u] + 1
                            order.append(w)
                distances.append(dist)
            days = [(i, rng.randrange(n)) for i in range(n)]
            events = [event for i, v in days for event in (("on", i), ("ask", v))]
            rows = [distances[v][:i + 1] for i, v in days]
            self.assertEqual(nearest(n, edges, events), list(map(min, rows)))
            self.assertEqual(deliveries(n, edges, days), list(map(sum, rows)))
            for k in range(1, n):
                expected = sum(d.count(k) for d in distances) // 2
                self.assertEqual(pair_count(n, edges, k), expected)

    def test_deep_path_and_invalid_input(self) -> None:
        edges = [(i, i + 1) for i in range(1499)]
        self.assertEqual(pair_count(1500, edges, 1499), 1)
        self.assertRaises(ValueError, decompose, 3, [(0, 1), (0, 1)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
