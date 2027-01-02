from collections import deque
from typing import List


class BfsSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        count = 0
        seen = [[False] * cols for _ in range(rows)]

        def bfs(r: int, c: int) -> None:
            queue = deque([(r, c)])
            seen[r][c] = True
            while queue:
                r, c = queue.popleft()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    if grid[nr][nc] == '0' or seen[nr][nc]:
                        continue
                    # Mark on discovery so two neighbors cannot queue the same cell.
                    seen[nr][nc] = True
                    queue.append((nr, nc))

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1' and not seen[i][j]:
                    count += 1
                    bfs(i, j)
        return count
