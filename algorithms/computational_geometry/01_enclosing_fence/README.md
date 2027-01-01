[Back to Computational Geometry](../README.md)

# Enclosing Fence

## Problem

Return the corners and twice the enclosed area of the smallest convex fence containing all integer points. Start at the lexicographically smallest corner and proceed counterclockwise. Remove duplicates and intermediate points on straight edges. A line or a point has zero area.

## Examples

```text
fence([(2, 0), (1, 0), (0, 1), (0, 0)])  →  ([(0, 0), (2, 0), (0, 1)], 2)
fence([(1, 1), (1, 1)])  →  ([(1, 1)], 0)
```

## Solution

Trace the convex hull and sum signed edge contributions. The shoelace formula adds the cross product of consecutive corners relative to the origin. Repeating the first corner closes the last edge. A triangle of base 2 and height 1 gives twice-area 2.

### First example, step by step

```text
lower boundary    (0,0) → (1,0) → (2,0)    remove (1,0)
upper boundary    (2,0) → (0,1) → (0,0)    keep (0,1)

The remaining corners contribute 0 + (2·1 − 0·0) + 0 = 2
to the signed twice-area.
```

**Complexity.** O(n log n) time and O(n) space.

## Python solution

[View the source](./enclosing_fence.py) · [Shared implementation](../computational_geometry.py)

```python
from algorithms.computational_geometry.computational_geometry import Point, cross, hull


def fence(points: list[Point]) -> tuple[list[Point], int]:
    corners = hull(points)
    twice_area = sum(cross((0, 0), corners[i - 1], p) for i, p in enumerate(corners))
    return corners, abs(twice_area)
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/computational_geometry/tests.py TestComputationalGeometry.test_enclosing_fence
```
