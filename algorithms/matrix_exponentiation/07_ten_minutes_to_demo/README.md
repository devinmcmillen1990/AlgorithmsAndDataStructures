[Back to Matrix Exponentiation](../README.md)

# Ten Minutes to Demo

**Topics** Markov chains, recovery, absorbing states, matrix exponentiation

## Problem

Your GPU server is healthy right now. A monitor checks it once a minute. If it is healthy, the next reading has a 10% chance of being degraded. If it is degraded, it has a 40% chance of recovering by the next check. Otherwise the reading stays the same.

The demo begins in ten minutes. Each teammate requires at least a 75% chance of passing their own test.

- The presenter needs a healthy reading when the demo starts. Does the server qualify?
- The reliability lead needs all ten readings to be healthy. Does the server qualify?

## Answer

**The presenter can use the server.** Its chance of being healthy at minute ten is **80.0195%**. The reliability lead's test fails because the chance of ten healthy checks in a row is only **34.8678%**.

## What does each state remember?

Imagine the server degrades in minute one and recovers in minute two. That history counts as a success for the presenter at minute two. The reliability lead has already seen a failed check.

For the presenter, use the column `[healthy, degraded]`. The first column of the matrix describes what happens to a healthy server, and the second describes a degraded one. Each column sums to 1.

```text
                current state
                healthy  degraded
next healthy    [ 0.90     0.40 ]
next degraded   [ 0.10     0.60 ]
```

For the reliability lead, change the column to `[all checks healthy, at least one failure]`. The second state is **absorbing**. Once a failure occurs, the chance of returning to a perfect history is zero.

```text
                    history so far
                    perfect   failed
still perfect       [ 0.90     0.00 ]
at least one miss   [ 0.10     1.00 ]
```

Both models start at `[1, 0]`. Raise each matrix to the number of minutes and read the top entry of its resulting column.

| Minutes | Healthy at this check | Healthy at every check |
| --- | --- | --- |
| 1 | 90% | 90% |
| 2 | 85% | 81% |
| 10 | 80.0195% | 34.8678% |

The four percentage points separating the two answers at minute two are exactly the chance of degrading and recovering, `0.10 × 0.40`. For the stricter test, multiplying `0.90` by itself ten times also gives the answer.

[Explore the final reading](../explorer.html#demo) · [Explore a perfect history](../explorer.html#demo-history)

## Python solution

[View the source](./ten_minutes_to_demo.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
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
```

## Running the script

Run this command from the repository root. `main()` prints a shorter example followed by the story's result.

```shell
python algorithms/matrix_exponentiation/07_ten_minutes_to_demo/ten_minutes_to_demo.py
```

```text
After 2 minutes (75% required)
  Presenter, healthy now: 85.0000% - yes
  Reliability lead, all checks healthy: 81.0000% - yes
After 10 minutes (75% required)
  Presenter, healthy now: 80.0195% - yes
  Reliability lead, all checks healthy: 34.8678% - no
```
