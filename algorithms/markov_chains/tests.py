import sys
import unittest
from fractions import Fraction
from importlib import import_module
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from algorithms.markov_chains.markov_chains import probabilities

forecast = import_module(
    "algorithms.markov_chains.01_state_forecast.state_forecast"
).forecast
chance = import_module(
    "algorithms.markov_chains.02_finish_probability.finish_probability"
).chance
minutes = import_module(
    "algorithms.markov_chains.03_inspection_queue.inspection_queue"
).minutes


class TestMarkovChains(unittest.TestCase):
    def test_state_forecast(self) -> None:
        self.assertEqual(forecast([[1, 0], [1, 1]], 0, 2), [0.25, 0.75])
        self.assertEqual(forecast([[0, 1], [1, 0]], 1, 0), [0.0, 1.0])
        self.assertEqual(forecast([[0, 1], [1, 0]], 0, 10**12 + 1), [0.0, 1.0])
        self.assertRaises(ValueError, forecast, [[1]], 0, -1)

    def test_finish_probability(self) -> None:
        self.assertEqual(chance([[1, 1, 0], [0, 0, 0], [0, 1, 1]], 1, 2, 0), Fraction(1, 2))
        self.assertEqual(chance([[1, 0], [0, 1]], 0, 0, 1), Fraction(1))
        self.assertEqual(chance([[1, 1, 0], [0, 2, 0], [0, 3, 1]], 1, 2, 0), Fraction(3, 4))
        self.assertRaises(ValueError, chance, [[1]], 0, 0, 0)

    def test_inspection_queue(self) -> None:
        self.assertEqual(minutes([[1, 0], [1, 1]], 0, 1), Fraction(2))
        self.assertEqual(minutes([[0, 0, 0], [1, 2, 0], [0, 1, 1]], 0, 2), Fraction(4))
        self.assertEqual(minutes([[1]], 0, 0), 0)
        self.assertEqual(minutes([[1, 0], [2, 1]], 0, 1), Fraction(3, 2))
        self.assertRaises(ValueError, minutes, [[1, 0], [0, 1]], 0, 1)

    def test_column_convention(self) -> None:
        weights = [[3, 2, 1], [1, 0, 3], [2, 2, 1]]
        p = probabilities(weights)
        state = [Fraction(1), Fraction(0), Fraction(0)]
        for step in range(20):
            actual = forecast(weights, 0, step)
            self.assertAlmostEqual(sum(actual), 1)
            for x, expected in zip(actual, state):
                self.assertAlmostEqual(x, float(expected))
            state = [sum(x * y for x, y in zip(row, state)) for row in p]
        for bad in ([], [[1, 0]], [[0]], [[-1]], [[True]]):
            self.assertRaises(ValueError, probabilities, bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
