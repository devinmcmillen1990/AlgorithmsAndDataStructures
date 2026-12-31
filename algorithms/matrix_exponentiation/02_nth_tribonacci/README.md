[Back to Matrix Exponentiation](../README.md)

# Nth Tribonacci Number

## Problem

Find `T(n)` for a nonnegative index `n`. Use `T(0) = 0`, `T(1) = 1`, and `T(2) = 1`. Starting at index 3, each term adds the previous three.

```text
index     0  1  2  3  4  5   6   7   8   9   10
T(n)      0  1  1  2  4  7  13  24  44  81  149
```

## Build one step

The next sum needs three values. Put them in a column from newest to oldest, with `T(t)` at the bottom. The first row of the matrix computes the sum. The two remaining rows shift values down one position.

```text
    transition       current state       next state
    [ 1  1  1 ]      [ T(t + 2) ]       [ T(t + 3) ]   sum all three
    [ 1  0  0 ]  ×   [ T(t + 1) ]   =   [ T(t + 2) ]   copy the old top
    [ 0  1  0 ]      [ T(t)     ]       [ T(t + 1) ]   copy the old middle
```

The first move is easy to check. Starting from `[1, 1, 0]`, the sum is 2. Keeping the first two old values gives the next column `[2, 1, 1]`.

## Worked example

For `n = 8`, the exponent is already a power of two. Three squarings build `M²`, `M⁴`, and `M⁸`.

| Steps | Top | Middle | Bottom | What the bottom represents |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 0 | `T(0)` |
| 1 | 2 | 1 | 1 | `T(1)` |
| 2 | 4 | 2 | 1 | `T(2)` |
| 4 | 13 | 7 | 4 | `T(4)` |
| 8 | 149 | 81 | 44 | `T(8)` |

### Why multiply by the starting column?

Each entry of the powered matrix is a coefficient. Its bottom row tells us how much each starting value contributes to the answer.

```text
          M⁸           initial         state at step 8
   [ 81  68  44 ]       [ 1 ]             [ 149 ]
   [ 44  37  24 ]   ×   [ 1 ]         =   [  81 ]
   [ 24  20  13 ]       [ 0 ]             [  44 ]
```

The bottom entry is `24·1 + 20·1 + 13·0 = 44`. Reading only `power[2][0]` would give 24 and miss the contribution from `T(1)`. The [Fibonacci shortcut](../01_nth_fibonacci/README.md) works there because its starting column has just one nonzero entry.

As a check, the three preceding terms are `T(5) = 7`, `T(6) = 13`, and `T(7) = 24`. Their sum is 44.

[Explore the Tribonacci states](../explorer.html#tribonacci)

## Python solution

[View the source](./nth_tribonacci.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def trib(n: int) -> int:
    """Return T(n) for T(0) = 0, T(1) = 1 and T(2) = 1."""
    # Each step advances the column [T(t + 2), T(t + 1), T(t)] by one term.
    transition = [
        [1, 1, 1],  # Add the three previous values to get T(t + 3).
        [1, 0, 0],  # Keep T(t + 2) in the middle.
        [0, 1, 0],  # Move T(t + 1) to the bottom.
    ]
    initial = [
        [1],  # T(2)
        [1],  # T(1)
        [0],  # T(0)
    ]
    state = multiply(matrix_power(transition, n), initial)
    return state[2][0]  # The bottom entry has advanced from T(0) to T(n).
```

The transition has a fixed size of `3 × 3`. For positive `n`, the algorithm uses `O(log(n + 1))` arithmetic operations and a constant number of matrix entries. The final multiplication produces a three-entry column.

## Running the tests

From the repository root, run the [Tribonacci tests](./tests.py).

```shell
python algorithms/matrix_exponentiation/02_nth_tribonacci/tests.py
```
