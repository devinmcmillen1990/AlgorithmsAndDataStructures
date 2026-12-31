import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # State order is triage, specialist, closed. A closed ticket stays closed.
    review = [
        [0.50, 0.10, 0.00],
        [0.30, 0.50, 0.00],
        [0.20, 0.40, 1.00],
    ]
    noon = [[1.0], [0.0], [0.0]]

    for hours in (2, 4):
        before = multiply(matrix_power(review, hours - 1), noon)
        after = multiply(review, before)
        closed = after[2][0]
        # Only the increase in the closed state belongs to this review.
        first_closed = closed - before[2][0]
        still_open = after[0][0] + after[1][0]
        print(f"{hours} p.m. review")
        print(f"  Closed by now: {closed:.2%}")
        print(f"  First closed at this review: {first_closed:.2%}")
        print(f"  Still open: {still_open:.2%}")
        if hours == 4:
            print(f"  Four-hour target of 70% met: {'yes' if closed >= 0.70 else 'no'}")


if __name__ == "__main__":
    main()
