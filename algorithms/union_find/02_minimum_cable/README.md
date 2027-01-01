[Back to Union-Find](../README.md)

# Minimum Cable Cost

## Problem

Connect n sites using a subset of undirected (u, v, cost) cables with nonnegative costs. Return the minimum total length or −1 if the sites cannot all be joined. A single site needs no cable.

## Examples

```text
minimum_cost(3, [(0, 1, 9), (1, 2, 2), (0, 2, 5)])  →  7
minimum_cost(3, [(0, 2, 1)])  →  -1
```

## Solution

Process cables in increasing order of cost. Kruskal’s algorithm takes a cable exactly when it joins two components. The cheapest crossing cable can replace any more expensive one across the same cut in an optimal tree.

### First example, step by step

```text
cost     cable      groups after considering it
  2      1 — 2      {0} {1,2}
  5      0 — 2      {0,1,2}
  9      0 — 1      already connected, skip
total = 2 + 5 = 7
```

**Complexity.** For m cables, O(n + m log(m + 1)) time and O(n + m) extra space including the sorted copy.

## Python solution

[View the source](./minimum_cable.py) · [Shared implementation](../union_find.py)

```python
from algorithms.union_find.union_find import UnionFind


def minimum_cost(n: int, cables: list[tuple[int, int, int]]) -> int:
    sites = UnionFind(n)
    total = 0
    for a, b, cost in sorted(cables, key=lambda edge: edge[2]):
        if sites.union(a, b):
            total += cost
    return total if sites.components <= 1 else -1
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/union_find/tests.py TestUnionFind.test_minimum_cable
```
