[Graphs](../../README.md) / [Number of Islands](../PROBLEM.md)

# Number of Islands - Breadth-First Search

Breadth-first search (BFS) visits an island in layers. Start from a previously unseen land cell and count one island. A first-in, first-out queue holds cells whose neighbors still need to be examined. Remove the oldest cell with `popleft()` and add its newly discovered land neighbors with `append()`.

Mark a cell in `seen` when it enters the queue. Otherwise two cells in the same layer could both schedule a shared neighbor. When the queue empties, all land reachable from the starting cell has been visited. The next unseen land cell must belong to a different island.

## Worked Example

Here are the land cells in the [example grid](../PROBLEM.md), labeled by `row * 5 + column`. The Python queue stores coordinates.

```text
 0   1   .   .   4
 5   6   .   .   .
 .   .  12   .  14
 .   .  17  18  19
```

The leftmost queue entry is processed next. Neighbors are checked in the order up, down, left, right.

| Action | Queue afterward | Distance from cell 0 |
| --- | --- | --- |
| Start at 0 | `[0]` | The starting cell is at distance 0. |
| Remove 0 | `[5, 1]` | Both 5 and 1 are one step away. |
| Remove 5 | `[1, 6]` | Discover 6 at distance 2 by walking through 5. |
| Remove 1 | `[6]` | The other route to 6 is also two steps. Cell 6 is already marked. |
| Remove 6 | `[]` | The first island is complete. |

The distances explain the order. The solution only needs the count, so it does not store distances. The next two searches start at cells 4 and 12. Cell 14 is reached from 12 through the bottom row. The final count is **3**.

## Python Solution

[View the Python source](./bfs_solution.py)

```python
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
```

## Time and Space Complexity

For `N = rows × cols`, the scan and traversal take **`O(N)` time**. Each land cell enters and leaves the queue once, and each has at most four neighbors. The visited grid and queue use **`O(N)` extra space** in the worst case. The input is preserved.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why use `deque`? | Appending and removing from opposite ends both take constant time. Removing index zero from a Python list shifts the remaining elements. |
| Do we need a separate loop for each layer? | Only when a result depends on distance. For counting components, it is enough to drain the queue. |
| Why do BFS and DFS agree? | Both visit exactly the land reachable from their start. [Iterative DFS](../02_iterative_dfs_stack/SOLUTION.md) changes the order by taking the most recent discovery first. |
| Could we mark land by changing the input? | Yes. Change each discovered land cell to water when enqueuing it. [In-place DFS](../04_in_place_dfs_memory_optimization/SOLUTION.md) shows the same idea with a stack. |
| Which approach works well for land added over time? | With [union-find](../05_union_find_disjoint_set/SOLUTION.md), each new cell can join its active neighbors without starting another full scan. |

[Back to Number of Islands](../PROBLEM.md)
