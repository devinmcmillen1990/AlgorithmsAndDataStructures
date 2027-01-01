[Back to Union-Find](../README.md)

# Components After Each Link

## Problem

Start with n isolated vertices numbered from zero. Return the number of connected groups after each undirected link arrives, including repeated links and self-loops.

## Examples

```text
group_counts(4, [(0, 1), (2, 3), (1, 2), (0, 3)])  →  [3, 2, 1, 1]
group_counts(1, [(0, 0)])  →  [1]
```

## Solution

Track the number of successful merges. A link inside one group cannot reduce the count. The final two links of the first example both touch the same group.

### First example, step by step

```text
link       components after the link       count
0 — 1      {0,1} {2} {3}                     3
2 — 3      {0,1} {2,3}                       2
1 — 2      {0,1,2,3}                         1
0 — 3      {0,1,2,3}                         1
```

**Complexity.** For m links, O(n + m α(n)) time and O(n) working space.

## Python solution

[View the source](./component_counts.py) · [Shared implementation](../union_find.py)

```python
from algorithms.union_find.union_find import UnionFind


def group_counts(n: int, links: list[tuple[int, int]]) -> list[int]:
    groups = UnionFind(n)
    counts = []
    for u, v in links:
        groups.union(u, v)
        counts.append(groups.components)
    return counts
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/union_find/tests.py TestUnionFind.test_component_counts
```
