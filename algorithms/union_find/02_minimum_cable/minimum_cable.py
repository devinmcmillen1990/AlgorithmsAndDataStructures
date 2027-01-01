from algorithms.union_find.union_find import UnionFind


def minimum_cost(n: int, cables: list[tuple[int, int, int]]) -> int:
    sites = UnionFind(n)
    total = 0
    for a, b, cost in sorted(cables, key=lambda edge: edge[2]):
        if sites.union(a, b):
            total += cost
    return total if sites.components <= 1 else -1
