from fractions import Fraction

from algorithms.linear_programming.linear_programming import maximize


def packing(n: int, edges: list[tuple[int, int]]) -> Fraction:
    if n < 0:
        raise ValueError("Negative vertex count")
    usage = [[0] * len(edges) for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        if a == b or not (0 <= a < n and 0 <= b < n):
            raise ValueError("Expected two distinct vertices")
        usage[a][i] = usage[b][i] = 1
    return maximize([1] * len(edges), usage, [1] * n)[0]
