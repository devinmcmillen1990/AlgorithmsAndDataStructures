[Back to Matrix Exponentiation](../README.md)

# Nth Fibonacci Number

## Problem

Find `F(n)` for a nonnegative index `n`. The first two values are `F(0) = 0` and `F(1) = 1`. Every later term is the sum of the previous two.

```text
index     0  1  2  3  4  5  6   7   8   9  10
F(n)      0  1  1  2  3  5  8  13  21  34  55
```

## Build one step

To compute a new term, carry the latest two terms in a column. Put the newer term on top and the term we want to read at the bottom. At time zero the column holds `[F(1), F(0)]`, or `[1, 0]`.

```text
   transition       current state       next state
    [ 1  1 ]        [ F(t + 1) ]       [ F(t + 1) + F(t) ]       [ F(t + 2) ]
    [ 1  0 ]    ×   [ F(t)     ]   =   [ F(t + 1)        ]   =   [ F(t + 1) ]
```

The first row computes a new sum. The second row carries the old top entry down, so the bottom index increases by exactly one. After `n` steps it is `F(n)`. Starting at `F(0)` is the reason the exponent is `n`.

## Worked example

For `n = 6`, the bottom entry moves through the sequence.

```text
step      0       1       2       3       4       5        6
top      [1]     [1]     [2]     [3]     [5]     [8]     [13]
             ─▶      ─▶      ─▶      ─▶      ─▶      ─▶
bottom   [0]     [1]     [1]     [2]     [3]     [5]     [ 8]
```

The code can make the same jump by combining powers. Since `6 = 2 + 4`, use `M² × M⁴`.

```text
     M²             M⁴             M⁶
  [ 2  1 ]       [ 5  3 ]       [ 13  8 ]
  [ 1  1 ]   ×   [ 3  2 ]   =   [  8  5 ]
```

### Why does the code return `power[1][0]`?

Multiplying any matrix by the column `[1, 0]` picks out its first column. The second column is multiplied by zero.

```text
  [ 13  8 ]       [ 1 ]       [ 13·1 + 8·0 ]       [ 13 ]
  [  8  5 ]   ×   [ 0 ]   =   [  8·1 + 5·0 ]   =   [  8 ]
```

The bottom of the first column is row 1, column 0 in Python. This shortcut also works for `n = 0`, because the identity matrix has a zero there. [Tribonacci](../02_nth_tribonacci/README.md) starts with two nonzero entries, so it uses a different final calculation.

[Explore the Fibonacci states](../explorer.html#fibonacci) or see why [counting walks](../03_counting_walks_in_a_graph/README.md) can use the same transition matrix.

## Python solution

[View the source](./nth_fibonacci.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power


def fib(n: int) -> int:
    """Return F(n) for F(0) = 0 and F(1) = 1."""
    # Read the state from top to bottom as F(t + 1), F(t).
    transition = [
        [1, 1],  # Add the two entries to get F(t + 2).
        [1, 0],  # Move F(t + 1) down one row.
    ]
    power = matrix_power(transition, n)

    # The initial column is [1, 0]. Multiplying by it selects column 0
    # of the power, whose bottom entry is F(n).
    return power[1][0]
```

The matrix is always `2 × 2`. For positive `n`, the algorithm uses `O(log(n + 1))` arithmetic operations and a constant number of matrix entries. The integers themselves grow with `n`.

## Running the tests

From the repository root, run the [Fibonacci tests](./tests.py).

```shell
python algorithms/matrix_exponentiation/01_nth_fibonacci/tests.py
```
