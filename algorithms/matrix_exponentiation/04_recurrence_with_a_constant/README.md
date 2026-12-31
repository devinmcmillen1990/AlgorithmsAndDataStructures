[Back to Matrix Exponentiation](../README.md)

# Recurrence with a Constant

## Problem

A processing system starts with one job in round zero. Each job produces two jobs for the next round, and an external system contributes three more jobs per round. How many jobs are there in round `n`?

```text
x(0) = 1
x(t + 1) = 2·x(t) + 3
```

## Where does the extra 1 come from?

A one-entry matrix can multiply the job count by 2. It has no separate input for the three arrivals. Give the state a second entry that always equals 1. Now the first row can compute `2·x + 3·1`.

```text
     rule          current          next
   [ 2  3 ]       [ x ]       [ 2·x + 3·1 ]       [ 2·x + 3 ]
   [ 0  1 ]   ×   [ 1 ]   =   [ 0·x + 1·1 ]   =   [    1    ]
```

The bottom row preserves the 1 for the next round. The two ones in the initial state have different jobs. The top one is the starting job count. The bottom one lets every round add a constant. If the system started with five jobs, the initial column would be `[5, 1]`.

## Worked example

For `n = 4`, compare the jobs produced internally with the three new arrivals in each round.

| Round | Jobs produced | Arrivals | State after the round |
| --- | --- | --- | --- |
| 0 | — | — | `[1, 1]` |
| 1 | `2 × 1 = 2` | 3 | `[5, 1]` |
| 2 | `2 × 5 = 10` | 3 | `[13, 1]` |
| 3 | `2 × 13 = 26` | 3 | `[29, 1]` |
| 4 | `2 × 29 = 58` | 3 | `[61, 1]` |

Squaring the transition twice gives the same result in a single four-round jump.

```text
      M                 M²                M⁴
   [ 2  3 ]          [ 4  9 ]          [ 16  45 ]
   [ 0  1 ]  ──▶     [ 0  1 ]  ──▶     [  0   1 ]

   [ 16  45 ]       [ 1 ]       [ 16·1 + 45·1 ]       [ 61 ]
   [  0   1 ]   ×   [ 1 ]   =   [       1     ]   =   [  1 ]
```

The starting job produces 16 descendants. The four groups of arrivals contribute `3·8 + 3·4 + 3·2 + 3 = 45` jobs. This explains why reading `power[0][0]` alone would miss 45 jobs. The answer is the top entry **after** multiplying by the initial state.

[Explore the job counts](../explorer.html#jobs)

## Python solution

[View the source](./recurrence_with_a_constant.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def job_count(n: int) -> int:
    """Return the jobs in round n, starting with one job in round zero."""
    # Extend the state with a permanent 1 so multiplication can add 3.
    transition = [
        [2, 3],  # Next job count = 2 * current jobs + 3 * 1.
        [0, 1],  # Preserve the 1 for the next round.
    ]
    initial = [[1], [1]]  # One starting job and the constant coordinate.
    state = multiply(matrix_power(transition, n), initial)
    return state[0][0]
```

For positive `n`, the fixed `2 × 2` transition takes `O(log(n + 1))` arithmetic operations and a constant number of matrix entries. The count itself needs more bits as it grows.

## General rule and a check

For any recurrence `x(t + 1) = a·x(t) + b`, use the rows `[a, b]` and `[0, 1]` with the initial column `[x(0), 1]`.

For this particular problem, adding 3 to both sides gives `x(t + 1) + 3 = 2·(x(t) + 3)`. The shifted count starts at 4 and doubles each round. The tests use `4·2^n - 3` as an independent check on the matrix result.

## Running the tests

From the repository root, run the [job-count tests](./tests.py).

```shell
python algorithms/matrix_exponentiation/04_recurrence_with_a_constant/tests.py
```
