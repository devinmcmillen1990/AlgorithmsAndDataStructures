from algorithms.computational_geometry.computational_geometry import Point, cross, hull


def fence(points: list[Point]) -> tuple[list[Point], int]:
    corners = hull(points)
    twice_area = sum(cross((0, 0), corners[i - 1], p) for i, p in enumerate(corners))
    return corners, abs(twice_area)
