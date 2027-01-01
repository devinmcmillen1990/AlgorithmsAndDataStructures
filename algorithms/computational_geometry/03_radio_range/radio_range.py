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
