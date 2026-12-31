[Back to Matrix Exponentiation](../README.md)

# Modified Climbing Stairs

## Problem

Start at stair 0 and reach stair `n` using moves of **1, 3, or 5 stairs**. Count every distinct order that lands exactly on the target. A two-stair or four-stair jump is forbidden, even though reaching those stairs by smaller moves is allowed.

For example, there is only one way to reach stair 2, `1 + 1`. There are two ways to reach stair 3, `1 + 1 + 1` and `3`.

## Why five rows for three moves?

Let `W(t)` be the number of climbs to stair `t`. To reach `t + 1`, a final move of 1 comes from `t`, a move of 3 comes from `t - 2`, and a move of 5 comes from `t - 4`.

```text
Previous stair       t      t − 1    t − 2    t − 3    t − 4
Distance to t + 1    1        2        3        4        5
Use this count?      1        0        1        0        1
```

The first row gives `W(t + 1) = W(t) + W(t - 2) + W(t - 4)`. The zeros skip counts for the two forbidden final moves. We still need to keep those counts because, one step later, their distances become 3 and 5.

```text
  [ 1  0  1  0  1 ]       [ W(t)     ]       [ W(t + 1) ]
  [ 1  0  0  0  0 ]       [ W(t − 1) ]       [ W(t)     ]
  [ 0  1  0  0  0 ]   ×   [ W(t − 2) ]   =   [ W(t − 1) ]
  [ 0  0  1  0  0 ]       [ W(t − 3) ]       [ W(t − 2) ]
  [ 0  0  0  1  0 ]       [ W(t − 4) ]       [ W(t − 3) ]
```

The initial column is `[1, 0, 0, 0, 0]`. The empty climb reaches stair zero, and the other four positions refer to stairs below ground.

## Worked example

Group the climbs to stair 6 by their last move.

| Final move | Starting stair | Ways to reach that stair | Contribution |
| --- | --- | --- | --- |
| 1 | 5 | `11111`, `113`, `131`, `311`, `5` | 5 |
| 3 | 3 | `111`, `3` | 2 |
| 5 | 1 | `1` | 1 |

This gives **8 climbs**. After five steps the column is `[5, 3, 2, 1, 1]`. Multiplying it by the top row of the matrix gives `5 + 0 + 2 + 0 + 1 = 8`. The code reaches the same answer by applying `M⁶` to the initial column.

[Explore the five counts](../explorer.html#modified-stairs) · [Compare with moves of 1 or 2](../05_climbing_stairs/README.md)

For positive `n`, the fixed `5 × 5` matrix takes `O(log(n + 1))` arithmetic operations and a constant number of matrix entries. The larger matrix tracks the longest allowed jump.

## Python solution

[View the source](./modified_climbing_stairs.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def modified_climb_stairs(n: int) -> int:
    """Count ordered climbs to stair n using moves of one, three, or five stairs."""
    # To reach t + 1, the last move must start at t, t - 2, or t - 4.
    transition = [
        [1, 0, 1, 0, 1],  # Sum only the allowed starting positions.
        [1, 0, 0, 0, 0],  # Shift the four newest counts down one row.
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0],
    ]
    initial = [[1], [0], [0], [0], [0]]  # One empty climb, none below zero.
    state = multiply(matrix_power(transition, n), initial)
    return state[0][0]
```

## Running the tests

From the repository root, run the [test cases](./tests.py).

```shell
python algorithms/matrix_exponentiation/06_modified_climbing_stairs/tests.py
```
