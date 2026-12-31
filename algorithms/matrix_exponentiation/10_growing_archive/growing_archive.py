import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # At the end of a day, keep the total, the NEXT upload, and a constant 1.
    day = [
        [1, 1, 0],  # Add the scheduled upload to the archive.
        [0, 1, 2],  # Increase the following upload by 2 GB.
        [0, 0, 1],  # Preserve the constant.
    ]
    initial = [[0], [8], [1]]  # Before the first upload.

    for days in (3, 12):
        state = multiply(matrix_power(day, days), initial)
        print(f"End of day {days}: {state[0][0]} GB stored")
        print(f"  Day {days + 1} upload: {state[1][0]} GB")


if __name__ == "__main__":
    main()
