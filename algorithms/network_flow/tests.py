import sys
import unittest
from importlib import import_module
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.network_flow.network_flow import max_flow

routes = import_module(
    "algorithms.network_flow.01_edge_disjoint_paths.edge_disjoint_paths"
).routes
matching = import_module(
    "algorithms.network_flow.02_shift_matching.shift_matching"
).matching
grant_value = import_module(
    "algorithms.network_flow.03_research_grants.research_grants"
).grant_value


class TestNetworkFlow(unittest.TestCase):
    def test_edge_disjoint_paths(self) -> None:
        self.assertEqual(routes(4, [(0, 1), (1, 3), (0, 2), (2, 3)]), 2)
        self.assertEqual(routes(3, [(0, 1)]), 0)
        self.assertEqual(routes(2, [(0, 1), (0, 1)]), 2)

    def test_shift_matching(self) -> None:
        self.assertEqual(matching([[0, 1], [0]], 2), 2)
        self.assertEqual(matching([[0], [0], []], 1), 1)
        self.assertEqual(matching([], 0), 0)
        self.assertEqual(matching([[], [0, 0]], 1), 1)

    def test_research_grants(self) -> None:
        self.assertEqual(grant_value([6, 5, -8], [(0, 2), (1, 2)]), 3)
        self.assertEqual(grant_value([4, -9], [(0, 1)]), 0)
        self.assertEqual(grant_value([5, -2], [(0, 1), (1, 0)]), 3)
        self.assertEqual(grant_value([], []), 0)

    def test_every_cut_on_small_graphs(self) -> None:
        rng = Random(987)
        for n in range(2, 8):
            for _ in range(25):
                edges = [(rng.randrange(n), rng.randrange(n), rng.randrange(6)) for _ in range(n * 3)]
                flow, side = max_flow(n, edges, 0, n - 1)
                self.assertIn(0, side)
                self.assertNotIn(n - 1, side)
                self.assertEqual(flow, sum(c for u, v, c in edges if u in side and v not in side))
                cuts = []
                for mask in range(1, 1 << (n - 1), 2):
                    cuts.append(sum(c for u, v, c in edges if mask >> u & 1 and not mask >> v & 1))
                self.assertEqual(flow, min(cuts))

    def test_deep_path(self) -> None:
        self.assertEqual(routes(1500, [(i, i + 1) for i in range(1499)]), 1)
        self.assertRaises(ValueError, max_flow, 2, [(0, 1, -1)], 0, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
