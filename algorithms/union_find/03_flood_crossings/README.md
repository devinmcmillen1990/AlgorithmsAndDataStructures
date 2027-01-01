[Back to Union-Find](../README.md)

# Flood Crossings

## Problem

A trail between two shelters is usable once the water drops to its listed safe height or lower. Given undirected (a, b, safe_height) trails and (start, end, water_height) trips, report which trips are possible in the original request order. Waiting at the start always succeeds.

## Examples

```text
crossings(3, [(0, 1, 5), (1, 2, 3)], [(0, 2, 3), (0, 2, 4)])  →  [True, False]
crossings(2, [], [(0, 0, 9), (0, 1, 0)])  →  [True, False]
```

## Solution

Sort trips from highest water to lowest. Trails become usable monotonically, so add each trail once and never remove it. Save each answer at its original index. In the first example the second trail is still submerged at height 4.

### First example, step by step

```text
water    newly open trail   connected groups    original slot
  4       0 — 1              {0,1} {2}          answer[1] = False
  3       1 — 2              {0,1,2}            answer[0] = True

Restore request order → [True, False]
```

**Complexity.** For m trails and q requests, O(n + (m + q) log(m + q + 1)) time and O(n + m + q) space.

## Python solution

[View the source](./flood_crossings.py) · [Shared implementation](../union_find.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.union_find.union_find import UnionFind


def crossings(n: int, trails: list[tuple[int, int, int]],
              trips: list[tuple[int, int, int]]) -> list[bool]:
    groups = UnionFind(n)
    edges = sorted(trails, key=lambda e: -e[2])
    answers = [False] * len(trips)
    i = 0
    for index in sorted(range(len(trips)), key=lambda j: -trips[j][2]):
        a, b, water = trips[index]
        while i < len(edges) and edges[i][2] >= water:
            groups.union(edges[i][0], edges[i][1])
            i += 1
        answers[index] = groups.find(a) == groups.find(b)
    return answers


def main() -> None:
    print(crossings(3, [(0, 1, 5), (1, 2, 3)], [(0, 2, 3), (0, 2, 4)]))
    print(crossings(2, [], [(0, 0, 9), (0, 1, 0)]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/union_find/tests.py TestUnionFind.test_flood_crossings
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/union_find/03_flood_crossings/flood_crossings.py
```

```text
[True, False]
[True, False]
```
