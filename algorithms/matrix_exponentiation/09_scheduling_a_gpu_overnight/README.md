[Back to Matrix Exponentiation](../README.md)

# Scheduling a GPU Overnight

**Topics** Counting constrained sequences, finite states, matrix exponentiation

## Problem

A dispatcher fills eight consecutive slots with batch jobs or interactive jobs. Cooling rules forbid three batch jobs in a row. Jobs of the same type are interchangeable, and no batch streak carries over from yesterday.

How many different eight-slot schedules can the dispatcher accept?

## Answer

There are **149 valid schedules**. Of these, 81 end in an interactive job, 44 end in exactly one consecutive batch job, and 24 end in two.

## What does the dispatcher need to remember?

Write `B` for batch and `I` for interactive. A schedule ending in `IB` can accept another batch job. One ending in `BB` must take an interactive job. Earlier slots no longer affect the next choice.

Store three counts in a column, one for each possible length of the trailing batch streak.

```text
zero trailing B  ── B ──▶  one trailing B  ── B ──▶  two trailing B
       ▲                          │                         │
       └──────────── I from any of the three states ───────┘
```

| Next streak | How to reach it | Row |
| --- | --- | --- |
| 0 | Append `I` to any valid schedule. | `[1, 1, 1]` |
| 1 | Append `B` after a streak of zero. | `[1, 0, 0]` |
| 2 | Append `B` after a streak of one. | `[0, 1, 0]` |

This transition counts choices. A column can sum to two because one schedule may have two valid extensions. In a probability model we would also need probabilities for selecting the jobs.

## Worked example

Start with `[1, 0, 0]`, representing one empty schedule. Apply the matrix once per slot, then **sum all three entries** because any ending streak is acceptable.

| Slots filled | Zero trailing B | One trailing B | Two trailing B | Total |
| --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 | 2 |
| 2 | 2 | 1 | 1 | 4 |
| 3 | 4 | 2 | 1 | 7 |
| 8 | 81 | 44 | 24 | 149 |

At three slots, seven of the eight possible strings are legal. Only `BBB` breaks the rule. The same three rows used in Tribonacci appear here because the streak can have three lengths.

[Explore the schedule counts](../explorer.html#schedules)

## Python solution

[View the source](./scheduling_a_gpu_overnight.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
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
```

## Running the script

Run this command from the repository root. `main()` prints a shorter example followed by the story's result.

```shell
python algorithms/matrix_exponentiation/09_scheduling_a_gpu_overnight/scheduling_a_gpu_overnight.py
```

```text
3 slots: 7 valid schedules
  Ending in 0, 1, or 2 batch jobs: [4, 2, 1]
8 slots: 149 valid schedules
  Ending in 0, 1, or 2 batch jobs: [81, 44, 24]
```
