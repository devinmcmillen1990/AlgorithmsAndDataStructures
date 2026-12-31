import sys
import unittest
from pathlib import Path


if __package__:
    from .counting_walks_in_a_graph import count_walks
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from counting_walks_in_a_graph import count_walks


class TestCountWalks(unittest.TestCase):
    def test_zero_steps(self) -> None:
        graph = [[0, 1], [1, 0]]
        for start in range(2):
            for end in range(2):
                with self.subTest(start=start, end=end):
                    self.assertEqual(count_walks(graph, start, end, 0), int(start == end))

    def test_two_vertex_example(self) -> None:
        graph = [[1, 1], [1, 0]]
        for steps, expected in ((1, 1), (2, 1), (3, 2), (6, 8), (10, 55)):
            with self.subTest(steps=steps):
                self.assertEqual(count_walks(graph, 0, 1, steps), expected)

    def test_direction_parallel_edges_and_exact_length(self) -> None:
        # A -> B has two choices, B -> C has three, and A -> C has one.
        graph = [[0, 0, 0], [2, 0, 0], [1, 3, 0]]
        self.assertEqual(count_walks(graph, 0, 1, 1), 2)
        self.assertEqual(count_walks(graph, 0, 2, 1), 1)
        self.assertEqual(count_walks(graph, 0, 2, 2), 6)
        self.assertEqual(count_walks(graph, 2, 0, 2), 0)
        self.assertEqual(count_walks(graph, 0, 2, 3), 0)

    def test_repeated_self_loops(self) -> None:
        self.assertEqual(count_walks([[3]], 0, 0, 5), 3 ** 5)
        self.assertEqual(count_walks([[0]], 0, 0, 1), 0)

    def test_invalid_vertex(self) -> None:
        graph = [[1, 1], [1, 0]]
        for start, end in ((-1, 0), (0, -1), (2, 0), (0, 2)):
            with self.subTest(start=start, end=end):
                self.assertRaises(ValueError, count_walks, graph, start, end, 1)
        self.assertRaises(TypeError, count_walks, graph, 0.5, 0, 1)

    def test_invalid_graph_or_step_count(self) -> None:
        self.assertRaises(ValueError, count_walks, [[1, 0]], 0, 0, 2)
        self.assertRaises(ValueError, count_walks, [[-1]], 0, 0, 2)
        self.assertRaises(TypeError, count_walks, [[1.5]], 0, 0, 2)
        self.assertRaises(ValueError, count_walks, [[1]], 0, 0, -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
