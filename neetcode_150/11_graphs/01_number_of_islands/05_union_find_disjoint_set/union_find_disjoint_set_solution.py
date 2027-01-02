from typing import List


class UnionFindDisjointSetSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        count = 0

        # Give every coordinate a slot so (r, c) maps directly to r * cols + c.
        # Each ID starts as its own root. Water slots never enter the island count.
        parent = list(range(rows * cols))
        size = [1] * (rows * cols)

        def find(x: int) -> int:
            # A root points to itself. Path halving skips one link at a time
            # and saves that shortcut for the next search in the same tree.
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> bool:
            """Return True only when two separate land components become one."""
            root_a = find(a)
            root_b = find(b)
            if root_a == root_b:
                # Another path already connects these cells. No island disappears.
                return False

            # Only roots have current sizes. Keep the larger tree's root so
            # the smaller tree gains one level and the larger one stays put.
            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            size[root_a] += size[root_b]
            return True

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '0':
                    continue

                # Start one island for this cell, then subtract one per successful
                # merge. The upper and left neighbors may already share a root.
                count += 1
                cell = i * cols + j

                # In row-major order, only up and left have been processed.
                # Down and right will check this cell when their turn comes.
                if i > 0 and grid[i - 1][j] == '1':
                    if union(cell, cell - cols):
                        count -= 1
                if j > 0 and grid[i][j - 1] == '1':
                    if union(cell, cell - 1):
                        count -= 1

        return count
