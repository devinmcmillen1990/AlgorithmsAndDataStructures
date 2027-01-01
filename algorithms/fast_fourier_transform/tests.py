import sys
import unittest
from importlib import import_module
from pathlib import Path
from random import Random


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.fast_fourier_transform.fast_fourier_transform import fft, convolve

multiply_digits = import_module(
    "algorithms.fast_fourier_transform.01_large_product.large_product"
).multiply_digits
pair_totals = import_module(
    "algorithms.fast_fourier_transform.02_pair_totals.pair_totals"
).pair_totals
align = import_module(
    "algorithms.fast_fourier_transform.03_sensor_alignment.sensor_alignment"
).align


class TestFastFourierTransform(unittest.TestCase):
    def test_large_product(self) -> None:
        self.assertEqual(multiply_digits("12", "34"), "408")
        self.assertEqual(multiply_digits("0099", "99"), "9801")
        self.assertEqual(multiply_digits("0", "233"), "0")
        self.assertEqual(multiply_digits("9" * 100, "9" * 100), str((10**100 - 1)**2))
        self.assertRaises(ValueError, multiply_digits, "1x", "2")

    def test_pair_totals(self) -> None:
        self.assertEqual(pair_totals([0, 1, 1], [1, 2]), [0, 1, 3, 2])
        self.assertEqual(pair_totals([0, 0], [0]), [2])
        self.assertEqual(pair_totals([2], [2, 2]), [0, 0, 0, 0, 2])

    def test_sensor_alignment(self) -> None:
        self.assertEqual(align([5, 2, 3, 1, 0], [3, 1]), 2)
        self.assertEqual(align([0, -1, 0, -1], [0, -1]), 0)
        self.assertRaises(ValueError, align, [], [1])
        self.assertEqual(align([-5, 2, 4], [3]), 1)

    def test_fft_and_direct_products(self) -> None:
        rng = Random(54)
        for n in range(1, 40):
            a = [rng.randrange(-1000, 1001) for _ in range(n)]
            b = [rng.randrange(-1000, 1001) for _ in range(n // 2 + 1)]
            direct = [0] * (len(a) + len(b) - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    direct[i + j] += x * y
            self.assertEqual(convolve(a, b), direct)
            scores = [sum((x - y) ** 2 for x, y in zip(a[i:], b))
                      for i in range(n - len(b) + 1)]
            self.assertEqual(align(a, b), scores.index(min(scores)))
        data = [1j, 2j, 3j, -2 + 0j]
        for a, b in zip(data, fft(fft(data), inverse=True)):
            self.assertAlmostEqual(abs(a - b), 0.0)
        self.assertEqual(convolve([], [1]), [])
        self.assertRaises(ValueError, fft, [0j] * 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
