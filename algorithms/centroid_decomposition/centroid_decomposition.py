Record = tuple[int, int, int]


def decompose(n: int, edges: list[tuple[int, int]]) -> list[list[Record]]:
    """For each vertex, record (centroid, distance, first branch from centroid)."""
    if n < 1 or len(edges) != n - 1:
        raise ValueError("Expected a nonempty tree with n - 1 edges")
    graph: list[list[int]] = [[] for _ in range(n)]
    for a, b in edges:
        if not (0 <= a < n and 0 <= b < n):
            raise ValueError("Unknown vertex")
        graph[a].append(b)
        graph[b].append(a)

    paths: list[list[Record]] = [[] for _ in range(n)]
    removed = [False] * n
    pending = [0]
    while pending:
        start = pending.pop()
        order = [start]
        parent = {start: -1}
        for v in order:
            for w in graph[v]:
                if removed[w] or w == parent[v]:
                    continue
                if w in parent:
                    raise ValueError("The graph has a cycle")
                parent[w] = v
                order.append(w)
        # Only the first traversal should span the tree. Even vertex 0 can
        # reappear later as the starting vertex of a smaller branch.
        if not paths[start] and len(order) != n:
            raise ValueError("Disconnected tree")

        # The component above v has total size minus v's subtree size.
        size = dict.fromkeys(order, 1)
        largest = dict.fromkeys(order, 0)
        for v in reversed(order):
            p = parent[v]
            if p != -1:
                size[p] += size[v]
                largest[p] = max(largest[p], size[v])
        center = next(v for v in order
                      if 2 * max(largest[v], len(order) - size[v]) <= len(order))
        removed[center] = True
        paths[center].append((center, 0, -1))
        for branch in graph[center]:
            if removed[branch]:
                continue
            pending.append(branch)
            stack = [(branch, center, 1)]
            while stack:
                v, p, distance = stack.pop()
                paths[v].append((center, distance, branch))
                for w in graph[v]:
                    if not removed[w] and w != p:
                        stack.append((w, v, distance + 1))
    return paths
