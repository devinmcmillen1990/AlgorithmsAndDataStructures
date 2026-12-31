import sys
import unittest
from pathlib import Path


if __package__:
    from .modified_climbing_stairs import modified_climb_stairs
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from modified_climbing_stairs import modified_climb_stairs


class TestModifiedClimbingStairs(unittest.TestCase):
    def test_known_counts(self) -> None:
        cases = {0: 1, 1: 1, 2: 1, 3: 2, 4: 3, 5: 5, 6: 8, 10: 47, 20: 4285, 50: 3237119305}
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(modified_climb_stairs(n), expected)

    def test_against_forward_counting(self) -> None:
        # Send each climb to every stair it can reach in one more move.
        ways = [1] + [0] * 100
        for n in range(len(ways)):
            with self.subTest(n=n):
                self.assertEqual(modified_climb_stairs(n), ways[n])
            for move in (1, 3, 5):
                if n + move < len(ways):
                    ways[n + move] += ways[n]

    def test_invalid_stair(self) -> None:
        self.assertRaises(ValueError, modified_climb_stairs, -1)
        self.assertRaises(TypeError, modified_climb_stairs, 1.5)
        self.assertRaises(TypeError, modified_climb_stairs, False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
