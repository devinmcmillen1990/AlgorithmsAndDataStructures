from algorithms.union_find.union_find import UnionFind


def group_counts(n: int, links: list[tuple[int, int]]) -> list[int]:
    groups = UnionFind(n)
    counts = []
    for u, v in links:
        groups.union(u, v)
        counts.append(groups.components)
    return counts
