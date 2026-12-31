import sys
import unittest
from pathlib import Path


if __package__:
    from .nth_fibonacci import fib
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from nth_fibonacci import fib


class TestFibonacci(unittest.TestCase):
    def test_known_values(self) -> None:
        cases = {0: 0, 1: 1, 2: 1, 6: 8, 10: 55, 20: 6765, 50: 12586269025}
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(fib(n), expected)

    def test_against_recurrence(self) -> None:
        current, following = 0, 1
        for n in range(101):
            with self.subTest(n=n):
                self.assertEqual(fib(n), current)
            current, following = following, current + following

    def test_invalid_index(self) -> None:
        self.assertRaises(ValueError, fib, -1)
        self.assertRaises(TypeError, fib, 2.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
