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
