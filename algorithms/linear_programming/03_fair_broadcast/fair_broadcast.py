import sys
from fractions import Fraction
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.linear_programming.linear_programming import maximize


def coverage(rates: list[list[int]], hours: int) -> Fraction:
    if not rates or any(rate < 0 for row in rates for rate in row):
        raise ValueError("Expected neighborhoods with nonnegative rates")
    count = len(rates[0])
    # The final column is the shared lower bound t.
    constraints = [[-rate for rate in row] + [1] for row in rates]
    constraints.append([1] * count + [0])
    objective = [0] * count + [1]
    return maximize(objective, constraints, [0] * len(rates) + [hours])[0]


def main() -> None:
    print(coverage([[1, 0], [0, 1]], 8))
    print(coverage([[2, 0], [0, 1]], 1))


if __name__ == "__main__":
    main()
