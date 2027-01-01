from collections import deque


def max_flow(n: int, edges: list[tuple[int, int, int]], source: int,
             sink: int) -> tuple[int, set[int]]:
    """Return the maximum integral flow and the source side of a minimum cut."""
    if source == sink or not (0 <= source < n and 0 <= sink < n):
        raise ValueError("Expected distinct source and sink vertices")
    adj: list[list[int]] = [[] for _ in range(n)]
    to: list[int] = []
    cap: list[int] = []
    for u, v, capacity in edges:
        if not (0 <= u < n and 0 <= v < n) or type(capacity) is not int or capacity < 0:
            raise ValueError("Invalid edge or capacity")
        # Consecutive IDs pair each edge with its own reverse, even for parallel arcs.
        adj[u].append(len(to))
        adj[v].append(len(to) + 1)
        to.extend((v, u))
        cap.extend((capacity, 0))

    total = 0
    while True:
        level = [-1] * n
        level[source] = 0
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for e in adj[u]:
                v = to[e]
                if cap[e] and level[v] == -1:
                    level[v] = level[u] + 1
                    queue.append(v)
        if level[sink] == -1:
            return total, {v for v in range(n) if level[v] >= 0}

        # A dead edge stays dead until the next BFS. Resume each search there.
        cursor = [0] * n
        path: list[int] = []
        u = source
        while True:
            if u == sink:
                amount = min(cap[e] for e in path)
                for e in path:
                    cap[e] -= amount
                    cap[e ^ 1] += amount
                total += amount
                path.clear()
                u = source
                continue
            if cursor[u] == len(adj[u]):
                if not path:
                    break
                u = to[path.pop() ^ 1]
                cursor[u] += 1
                continue
            e = adj[u][cursor[u]]
            if cap[e] and level[to[e]] == level[u] + 1:
                path.append(e)
                u = to[e]
            else:
                cursor[u] += 1
