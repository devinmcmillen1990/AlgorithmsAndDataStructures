from typing import List


class RecursiveDfsSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        count = 0
        seen = [[False] * cols for _ in range(rows)]
        pending: list[tuple[int, int]] = []

        # One island can be a path thousands of cells long. Pause deep branches
        # and resume them after unwinding, without changing Python's recursion limit.
        max_depth = 256

        def dfs(r: int, c: int, depth: int = 1) -> None:
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                if grid[nr][nc] == '0' or seen[nr][nc]:
                    continue
                seen[nr][nc] = True
                if depth == max_depth:
                    pending.append((nr, nc))
                else:
                    dfs(nr, nc, depth + 1)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1' and not seen[i][j]:
                    count += 1
                    seen[i][j] = True
                    dfs(i, j)
                    # Deferred cells belong to this same island.
                    while pending:
                        dfs(*pending.pop())
        return count
