from typing import List


class IterativeDfsSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        count = 0
        seen = [[False] * cols for _ in range(rows)]

        def dfs(r: int, c: int) -> None:
            stack = [(r, c)]
            seen[r][c] = True
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    if grid[nr][nc] == '0' or seen[nr][nc]:
                        continue
                    # Mark on discovery so two neighbors cannot push the same cell.
                    seen[nr][nc] = True
                    stack.append((nr, nc))

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1' and not seen[i][j]:
                    count += 1
                    dfs(i, j)
        return count
