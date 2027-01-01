[Back to Computational Geometry](../README.md)

# Radio Range

## Problem

A park needs one transmission range that allows any two stations to communicate directly. Given integer locations, return the square of the smallest sufficient range. With fewer than two distinct stations, return zero.

## Examples

```text
range_squared([(0, 0), (4, 0), (4, 3), (0, 3), (2, 1)])  →  25
range_squared([(1, 2), (4, 6), (7, 10)])  →  100
```

## Solution

Only hull vertices can form a farthest pair. Rotating calipers advances an opposite vertex while its triangle area with the current edge increases. The opposite index progresses around the hull once. Check both endpoints and both sides of any tie so parallel edges are covered.

### First example, step by step

```text
candidate range     squared distance       covers all five points?
horizontal side        4² = 16                     no
vertical side          3² = 9                      no
diagonal               4² + 3² = 25                yes
```

**Complexity.** O(n log n) time for the hull, O(h) for h corners after that and O(n) auxiliary space.

## Python solution

[View the source](./radio_range.py) · [Shared implementation](../computational_geometry.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.computational_geometry.computational_geometry import Point, cross, hull, squared


def range_squared(points: list[Point]) -> int:
    p = hull(points)
    n = len(p)
    if n < 3:
        return squared(p[0], p[1]) if n == 2 else 0

    best, j = 0, 1
    for i, a in enumerate(p):
        b = p[(i + 1) % n]
        while cross(a, b, p[(j + 1) % n]) > cross(a, b, p[j]):
            j = (j + 1) % n
        best = max(best, squared(a, p[j]), squared(b, p[j]))
        other = p[(j + 1) % n]
        if cross(a, b, other) == cross(a, b, p[j]):
            best = max(best, squared(a, other), squared(b, other))
    return best


def main() -> None:
    print(range_squared([(0, 0), (4, 0), (4, 3), (0, 3), (2, 1)]))
    print(range_squared([(1, 2), (4, 6), (7, 10)]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/computational_geometry/tests.py TestComputationalGeometry.test_radio_range
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/computational_geometry/03_radio_range/radio_range.py
```

```text
25
100
```
