[Back to Linear Programming](../README.md)

# Fair Broadcast

## Problem

A station has a nonnegative number of hours to split among transmitters. Each row gives a neighborhood’s nonnegative coverage per hour for each transmitter. Time is divisible. Maximize the coverage guaranteed to every neighborhood.

## Examples

```text
coverage([[1, 0], [0, 1]], 8)  →  Fraction(4)
coverage([[2, 0], [0, 1]], 1)  →  Fraction(2, 3)
```

## Solution

Introduce a variable t for the minimum coverage. Each neighborhood imposes t minus its weighted hours ≤ 0. Maximize t with a final inequality limiting total hours. For the second example, allocating 1/3 hour to the first transmitter and 2/3 to the second gives each neighborhood 2/3 coverage.

### First example, step by step

```text
hours assigned      coverage A     coverage B    guaranteed
  8 and 0                8              0             0
  5 and 3                5              3             3
  4 and 4                4              4             4

Giving both neighborhoods more than four would require over eight hours.
```

**Complexity.** With h neighborhoods and r transmitters, one simplex solve uses h + 1 constraints and r + 1 variables. Each pivot takes O((h + 1)(h + r + 1)) arithmetic operations.

## Python solution

[View the source](./fair_broadcast.py) · [Shared implementation](../linear_programming.py)

```python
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
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/linear_programming/tests.py TestLinearProgramming.test_fair_broadcast
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/linear_programming/03_fair_broadcast/fair_broadcast.py
```

```text
4
2/3
```
