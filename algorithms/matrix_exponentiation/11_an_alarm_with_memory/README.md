[Back to Matrix Exponentiation](../README.md)

# An Alarm with Memory

**Topics** Markov chains, consecutive events, absorbing states, matrix exponentiation

## Problem

A temperature sensor independently reports high on 20% of its readings. The controller trips only after two consecutive high readings. Once tripped, it stays tripped. It starts clear with no previous high.

What is the probability that the alarm has tripped by reading six?

## Answer

The probability is **16.4416%**. This includes alarms that tripped earlier and stayed tripped even if later readings were normal.

## What history matters?

Consider two controllers that have yet to trip. If the most recent reading was normal, a high reading starts a streak. If the most recent reading was high, the same new reading trips the controller. Remembering that single difference is enough.

```mermaid
flowchart LR
    C(Clear) -->|High 20%| H(One high)
    C -->|Normal 80%| C
    H -->|Normal 80%| C
    H -->|High 20%| T(Tripped)
    T -->|Any reading 100%| T
```

Use the column `[clear, one high, tripped]`. Each column of the matrix describes what happens to one current state.

```text
                  clear   one high   tripped
   to clear       [ 0.8      0.8        0 ]
   to one high    [ 0.2      0.0        0 ]
   to tripped     [ 0.0      0.2        1 ]
```

The bottom row adds 20% of the previous one-high group to everyone already tripped. The final 1 makes the tripped state absorbing.

## Worked example

Start with `[1, 0, 0]` and apply the transition once per reading. The entries in each row below add to 100%.

| Readings | Clear | One high | Tripped by now |
| --- | --- | --- | --- |
| 0 | 100% | 0% | 0% |
| 1 | 80% | 20% | 0% |
| 2 | 80% | 16% | 4% |
| 3 | 76.8% | 16% | 7.2% |
| 4 | 74.24% | 15.36% | 10.4% |
| 5 | 71.68% | 14.848% | 13.472% |
| 6 | 69.2224% | 14.336% | 16.4416% |

At reading two the only way to trip is to see two highs, with probability `0.2 × 0.2 = 0.04`. There are five adjacent pairs in six readings, but adding five copies of 4% would double-count overlapping events. Three consecutive highs already contain two pairs. The absorbing state counts each history once.

For the sixth reading alone, `0.2 × 14.848% = 2.9696%` newly trip. Adding the 13.472% already tripped gives the answer.

[Explore the alarm states](../explorer.html#alarm)

## Python solution

[View the source](./an_alarm_with_memory.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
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
```

## Running the script

Run this command from the repository root. `main()` prints a shorter example followed by the story's result.

```shell
python algorithms/matrix_exponentiation/11_an_alarm_with_memory/an_alarm_with_memory.py
```

```text
Tripped by reading 2: 4.0000%
Tripped by reading 6: 16.4416%
```
