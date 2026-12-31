import sys
import unittest
from math import comb
from pathlib import Path


if __package__:
    from .climbing_stairs import climb_stairs
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from climbing_stairs import climb_stairs


class TestClimbingStairs(unittest.TestCase):
    def test_known_counts(self) -> None:
        cases = {0: 1, 1: 1, 2: 2, 3: 3, 4: 5, 5: 8, 10: 89, 20: 10946, 50: 20365011074}
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(climb_stairs(n), expected)

    def test_against_counting_move_orders(self) -> None:
        # With k double moves, there are n - k moves total. Choose k positions.
        for n in range(101):
            with self.subTest(n=n):
                expected = sum(comb(n - k, k) for k in range(n // 2 + 1))
                self.assertEqual(climb_stairs(n), expected)

    def test_invalid_stair(self) -> None:
        self.assertRaises(ValueError, climb_stairs, -1)
        self.assertRaises(TypeError, climb_stairs, 2.5)
        self.assertRaises(TypeError, climb_stairs, True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
