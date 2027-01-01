class UnionFind:
    """Maintain a partition of 0 through n - 1 under merges."""

    def __init__(self, n: int):
        if n < 0:
            raise ValueError("Negative vertex count")
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, v: int) -> int:
        if not 0 <= v < len(self.parent):
            raise IndexError("Unknown vertex")
        while v != self.parent[v]:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def union(self, a: int, b: int) -> bool:
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        self.components -= 1
        return True
