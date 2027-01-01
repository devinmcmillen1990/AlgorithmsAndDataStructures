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
