import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # Count schedules ending in zero, one, or two consecutive batch jobs.
    transition = [
        [1, 1, 1],  # An interactive job resets any streak.
        [1, 0, 0],  # A batch job starts a streak.
        [0, 1, 0],  # A second batch job is allowed. A third has no transition.
    ]
    initial = [[1], [0], [0]]  # One empty schedule with no carryover.

    for slots in (3, 8):
        state = multiply(matrix_power(transition, slots), initial)
        counts = [row[0] for row in state]
        print(f"{slots} slots: {sum(counts)} valid schedules")
        print(f"  Ending in 0, 1, or 2 batch jobs: {counts}")


if __name__ == "__main__":
    main()
