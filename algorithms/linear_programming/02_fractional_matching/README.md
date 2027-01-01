[Back to Linear Programming](../README.md)

# Fractional Edge Packing

## Problem

Each vertex of an undirected graph has one unit of capacity. Give each edge a nonnegative real weight. The sum incident to each vertex must be at most one. Return the largest sum of all assigned weights. Endpoints are distinct vertices numbered from zero.

## Examples

```text
packing(3, [(0, 1), (1, 2), (2, 0)])  →  Fraction(3, 2)
packing(4, [(0, 1), (2, 3)])  →  Fraction(2)
```

## Solution

Make each edge a variable that consumes capacity at both endpoints. In a triangle assigning one half to every edge gives 3/2. Adding all three constraints counts each edge twice, proving no larger total is possible. Whole-edge matching would allow only one edge.

### First example, step by step

```text
edge          assigned weight
0 — 1              1/2
1 — 2              1/2
2 — 0              1/2

Every vertex sees two halves, using its full capacity of one.
```

**Complexity.** With V vertices and E edges, the tableau has O((V + 1)(E + V + 1)) entries. Each pivot takes that many arithmetic operations in the worst case.

## Python solution

[View the source](./fractional_matching.py) · [Shared implementation](../linear_programming.py)

```python
from fractions import Fraction

from algorithms.linear_programming.linear_programming import maximize


def packing(n: int, edges: list[tuple[int, int]]) -> Fraction:
    if n < 0:
        raise ValueError("Negative vertex count")
    usage = [[0] * len(edges) for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        if a == b or not (0 <= a < n and 0 <= b < n):
            raise ValueError("Expected two distinct vertices")
        usage[a][i] = usage[b][i] = 1
    return maximize([1] * len(edges), usage, [1] * n)[0]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/linear_programming/tests.py TestLinearProgramming.test_fractional_matching
```
