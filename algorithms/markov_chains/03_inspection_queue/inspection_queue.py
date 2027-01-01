import sys
from fractions import Fraction
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.markov_chains.markov_chains import Weights, first_step


def minutes(weights: Weights, start: int, release: int) -> Fraction:
    if not 0 <= start < len(weights):
        raise ValueError("Unknown start state")
    return first_step(weights, {release: 0}, reward=1)[start]


def main() -> None:
    print(minutes([[1, 0], [1, 1]], 0, 1))
    print(minutes([[0, 0, 0], [1, 2, 0], [0, 1, 1]], 0, 2))


if __name__ == "__main__":
    main()
