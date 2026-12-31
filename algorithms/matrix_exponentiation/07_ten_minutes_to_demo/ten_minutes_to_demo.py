import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # Columns describe the current state. Each row is a possible next state.
    status = [
        [0.90, 0.40],  # Healthy next minute, including recoveries.
        [0.10, 0.60],  # Degraded next minute.
    ]
    history = [
        [0.90, 0.00],  # Every check so far has been healthy.
        [0.10, 1.00],  # At least one check failed. A recovery cannot erase it.
    ]
    initial = [[1.0], [0.0]]
    target = 0.75

    for minutes in (2, 10):
        healthy = multiply(matrix_power(status, minutes), initial)[0][0]
        uninterrupted = multiply(matrix_power(history, minutes), initial)[0][0]
        presenter = "yes" if healthy >= target else "no"
        lead = "yes" if uninterrupted >= target else "no"
        print(f"After {minutes} minutes (75% required)")
        print(f"  Presenter, healthy now: {healthy:.4%} - {presenter}")
        print(f"  Reliability lead, all checks healthy: {uninterrupted:.4%} - {lead}")


if __name__ == "__main__":
    main()
