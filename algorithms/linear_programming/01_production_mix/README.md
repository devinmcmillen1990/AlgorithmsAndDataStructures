[Back to Linear Programming](../README.md)

# Best Production Mix

## Problem

Choose nonnegative quantities of divisible goods to maximize profit. Each row of usage gives the resource needed per unit of each good. The corresponding nonnegative capacity limits that resource. Return the exact optimal profit for a bounded plan.

## Examples

```text
profit([3, 2], [[1, 1], [1, 0], [0, 1]], [4, 2, 3])  →  Fraction(10)
profit([5], [[2]], [3])  →  Fraction(15, 2)
```

## Solution

Use one decision variable per product and one inequality per resource. In the first example, two units of each product earn 10. The total production limit and the first product limit are both tight.

### First example, step by step

```text
choose x = 2 and y = 2
total limit       2 + 2 = 4 ≤ 4
individual caps   2 ≤ 2 and 2 ≤ 3
profit            3·2 + 2·2 = 10

For every feasible plan, 3x + 2y = 2(x + y) + x ≤ 2·4 + 2 = 10.
```

**Complexity.** One simplex solve with n product variables and m resource constraints. The tableau occupies O((m + 1)(n + m + 1)) entries and each pivot scans it.

## Python solution

[View the source](./production_mix.py) · [Shared implementation](../linear_programming.py)

```python
from fractions import Fraction

from algorithms.linear_programming.linear_programming import maximize


def profit(margins: list[int], usage: list[list[int]], capacity: list[int]) -> Fraction:
    value, _ = maximize(margins, usage, capacity)
    return value
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/linear_programming/tests.py TestLinearProgramming.test_production_mix
```
