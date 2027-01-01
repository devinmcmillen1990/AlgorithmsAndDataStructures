[Back to Computational Geometry](../README.md)

# Closest Pair

## Problem

Given at least two integer coordinates, return the smallest squared Euclidean distance between two different entries. Identical locations give zero.

## Examples

```text
closest([(0, 0), (4, 3), (5, 4), (9, 9)])  →  2
closest([(4, 1), (4, 1)])  →  0
```

## Solution

Split the x-sorted points in half and solve each half. A closer pair spanning the split must lie in a narrow strip. Merge the two y-sorted results and compare nearby points in the strip. Each half already has a minimum separation, so only a constant number of strip neighbors can fit within that distance.

### First example, step by step

```text
left half     (0,0) and (4,3)    squared gap 16 + 9 = 25
right half    (5,4) and (9,9)    squared gap 16 + 25 = 41
crossing      (4,3) and (5,4)    squared gap 1 + 1 = 2

The closest pair straddles the split.
```

**Complexity.** O(n log n) time with linear work per recursion level. O(n) peak auxiliary space.

## Python solution

[View the source](./closest_pair.py) · [Shared implementation](../computational_geometry.py)

```python
from heapq import merge

from algorithms.computational_geometry.computational_geometry import Point, squared


def closest(points: list[Point]) -> int:
    if len(points) < 2:
        raise ValueError("At least two entries are required")
    if len(set(points)) < len(points):
        return 0

    def by_y(p: Point) -> int:
        return p[1]

    def solve(row: list[Point]) -> tuple[int, list[Point]]:
        if len(row) <= 3:
            best = min(squared(a, b) for i, a in enumerate(row) for b in row[:i])
            return best, sorted(row, key=by_y)

        mid = len(row) // 2
        left, a = solve(row[:mid])
        right, b = solve(row[mid:])
        best = min(left, right)
        ordered = list(merge(a, b, key=by_y))
        strip = [p for p in ordered if (p[0] - row[mid][0]) ** 2 < best]
        for i, p in enumerate(strip):
            # Points beyond this vertical gap cannot improve the best distance.
            j = i - 1
            while j >= 0 and (p[1] - strip[j][1]) ** 2 < best:
                best = min(best, squared(p, strip[j]))
                j -= 1
        return best, ordered

    return solve(sorted(points))[0]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/computational_geometry/tests.py TestComputationalGeometry.test_closest_pair
```
