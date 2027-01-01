[Back to Centroid Decomposition](../README.md)

# Pairs at Exact Distance

## Problem

Count unordered pairs of distinct vertices exactly k edges apart in a tree. Avoid building an all-pairs distance matrix.

## Examples

```text
pair_count(4, [(0, 1), (1, 2), (2, 3)], 2)  →  2
pair_count(4, [(0, 1), (0, 2), (0, 3)], 2)  →  3
```

## Solution

At each centroid look up the complementary distance k − d among earlier vertices. Subtract those in the current branch because their connecting path avoids this centroid. Record the current vertex only after the lookup. The vertex order counts each pair once and the branch subtraction counts it at exactly one level.

### First example, step by step

```text
path              0 — 1 — 2 — 3
distance two      0 — 1 — 2       pair (0, 2)
                      1 — 2 — 3   pair (1, 3)

At center 1 the first pair uses different branches.
The second pair includes the center itself.
```

**Complexity.** O(n log(n + 1)) expected time and space using dictionary counts.

## Python solution

[View the source](./pairs_at_distance.py) · [Shared implementation](../centroid_decomposition.py)

```python
from collections import Counter

from algorithms.centroid_decomposition.centroid_decomposition import decompose


def pair_count(n: int, edges: list[tuple[int, int]], k: int) -> int:
    paths = decompose(n, edges)
    totals: Counter[tuple[int, int]] = Counter()
    branches: Counter[tuple[int, int, int]] = Counter()
    result = 0
    for path in paths:
        for center, distance, branch in path:
            other = k - distance
            result += totals[center, other] - branches[center, branch, other]
            totals[center, distance] += 1
            branches[center, branch, distance] += 1
    return result
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/centroid_decomposition/tests.py TestCentroidDecomposition.test_pairs_at_distance
```
