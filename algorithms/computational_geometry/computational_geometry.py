Point = tuple[int, int]


def cross(a: Point, b: Point, c: Point) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def squared(a: Point, b: Point) -> int:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def hull(points: list[Point]) -> list[Point]:
    ordered = sorted(set(points))
    if len(ordered) <= 1:
        return ordered

    def chain(sequence: list[Point]) -> list[Point]:
        boundary: list[Point] = []
        for p in sequence:
            while len(boundary) >= 2 and cross(boundary[-2], boundary[-1], p) <= 0:
                boundary.pop()
            boundary.append(p)
        return boundary

    # Both chains include both endpoints. Keep each endpoint once.
    return chain(ordered)[:-1] + chain(ordered[::-1])[:-1]
