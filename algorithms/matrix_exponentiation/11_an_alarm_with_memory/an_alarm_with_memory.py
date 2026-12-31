import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # State order is clear, one high, tripped.
    reading = [
        [0.80, 0.80, 0.00],  # A normal reading clears an unfinished streak.
        [0.20, 0.00, 0.00],  # A high after clear starts a streak.
        [0.00, 0.20, 1.00],  # A second high trips the alarm permanently.
    ]
    initial = [[1.0], [0.0], [0.0]]

    for readings in (2, 6):
        state = multiply(matrix_power(reading, readings), initial)
        print(f"Tripped by reading {readings}: {state[2][0]:.4%}")


if __name__ == "__main__":
    main()
