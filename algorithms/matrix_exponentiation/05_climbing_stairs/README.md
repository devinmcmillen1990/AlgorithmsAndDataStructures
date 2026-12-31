[Back to Matrix Exponentiation](../README.md)

# Climbing Stairs

## Problem

You start on the ground at stair 0. Each move takes you up **one or two stairs**. How many ordered sequences of moves land exactly on stair `n`? The target is a nonnegative integer.

For `n = 3`, the climbs are `1 + 1 + 1`, `1 + 2`, and `2 + 1`. Changing the order gives a different climb.

## Think about the last move

Let `W(t)` count the climbs to stair `t`. Every climb to the next stair ends in one of two ways.

```text
stair t     ─── move 1 ───▶  stair t + 1
stair t − 1 ─── move 2 ───▶  stair t + 1
```

The groups cannot overlap because their final moves differ. Add their counts to get `W(t + 1) = W(t) + W(t - 1)`.

There is one way to reach stair zero from the ground, the empty sequence of moves. Stairs below zero contribute no climbs. These starting counts make the same rule work for the first step.

## Build the transition

Keep the current and preceding counts in a column. The first row adds them, and the second row saves the current count for the next step.

```text
  [ 1  1 ]       [ W(t)     ]       [ W(t + 1) ]
  [ 1  0 ]   ×   [ W(t − 1) ]   =   [ W(t)     ]
```

The starting column is `[1, 0]`. After `n` transitions the **top** entry holds `W(n)`. This is the same matrix used for Fibonacci. The top row gives `F(n + 1)`, which is the number of climbs.

## Worked example

For four stairs, the counts progress as follows.

| Stair | End with 1 | End with 2 | Total climbs |
| --- | --- | --- | --- |
| 0 | — | — | 1 empty climb |
| 1 | 1 | 0 | 1 |
| 2 | 1 | 1 | 2 |
| 3 | 2 | 1 | 3 |
| 4 | 3 | 2 | 5 |

```text
       M⁴          start       stair 4
   [ 5  3 ]       [ 1 ]       [ 5 ]
   [ 3  2 ]   ×   [ 0 ]   =   [ 3 ]
```

The five climbs are `1111`, `112`, `121`, `211`, and `22`, where each digit is one move. The tests independently count how many positions the two-stair moves can occupy.

[Explore the stair counts](../explorer.html#stairs) · [Try moves of 1, 3, or 5](../06_modified_climbing_stairs/README.md)

For positive `n`, the fixed `2 × 2` matrix takes `O(log(n + 1))` arithmetic operations and a constant number of matrix entries. The counts grow with `n`.

## Python solution

[View the source](./climbing_stairs.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def climb_stairs(n: int) -> int:
    """Count ordered climbs to stair n using moves of one or two stairs."""
    # Keep the ways to reach stair t and stair t - 1, newest first.
    transition = [
        [1, 1],  # The last move to t + 1 starts at t or t - 1.
        [1, 0],  # The count for stair t moves down one row.
    ]
    initial = [[1], [0]]  # One empty climb to stair zero, none to stair -1.
    state = multiply(matrix_power(transition, n), initial)
    return state[0][0]
```

## Running the tests

From the repository root, run the [test cases](./tests.py).

```shell
python algorithms/matrix_exponentiation/05_climbing_stairs/tests.py
```
