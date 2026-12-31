import sys
import unittest
from pathlib import Path


if __package__:
    from .nth_tribonacci import trib
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from nth_tribonacci import trib


class TestTribonacci(unittest.TestCase):
    def test_known_values(self) -> None:
        cases = {0: 0, 1: 1, 2: 1, 3: 2, 4: 4, 8: 44, 9: 81, 20: 66012, 50: 5742568741225}
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(trib(n), expected)

    def test_against_recurrence(self) -> None:
        first, second, third = 0, 1, 1
        for n in range(101):
            with self.subTest(n=n):
                self.assertEqual(trib(n), first)
            first, second, third = second, third, first + second + third

    def test_invalid_index(self) -> None:
        self.assertRaises(ValueError, trib, -1)
        self.assertRaises(TypeError, trib, False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
