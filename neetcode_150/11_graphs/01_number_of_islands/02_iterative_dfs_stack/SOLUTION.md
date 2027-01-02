[Graphs](../../README.md) / [Number of Islands](../PROBLEM.md)

# Number of Islands - Iterative DFS with a Stack

Use a Python list as a last-in, first-out stack. Each entry is a land cell that has been discovered and still needs its neighbors checked. A stack lets us explore a long path without nesting Python calls.

The outer scan starts a search only on unseen land. Mark the starting cell, then repeatedly pop a cell, inspect its four neighbors and push any newly discovered land. The stack empties when the entire island has been explored.

## Worked Example

The [example grid](../PROBLEM.md) has five columns. Each label is `row * 5 + column`. The code keeps the actual `(row, column)` pairs on the stack.

```text
 0   1   .   .   4
 5   6   .   .   .
 .   .  12   .  14
 .   .  17  18  19
```

The rightmost stack entry is next to be popped. Neighbors are considered in the order up, down, left, right.

| Action | Stack afterward | Why |
| --- | --- | --- |
| Start at 0 | `[0]` | Mark 0 and count the first island. |
| Pop 0 | `[5, 1]` | Discover 5 below, then 1 to the right. |
| Pop 1 | `[5, 6]` | Discover 6 below. Cell 0 is already marked. |
| Pop 6 | `[5]` | Cell 5 was marked when pushed, even though it is still waiting. |
| Pop 5 | `[]` | No unseen neighbors remain. |

Cell 4 later starts the second search, and cell 12 starts the third. That last search follows `12 → 17 → 18 → 19 → 14`. The final answer is **3**.

## Why the neighbor check matters

The popped cell `(r, c)` is already marked. Checking `seen[r][c]` inside the neighbor loop would therefore skip every neighbor. The question to ask is whether the **candidate** `(nr, nc)` is marked. If it is new land, set `seen[nr][nc]` before pushing it. This also prevents duplicate stack entries when several cells share a neighbor.

## Python Solution

[View the Python source](./iterative_dfs_stack_solution.py)

```python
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
```

## Time and Space Complexity

For `N = rows × cols`, the scan and traversal take **`O(N)` time**. Each land cell is pushed and popped once. The visited grid and stack use **`O(N)` extra space** in the worst case. The input is preserved.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why does this visit 1 before 5? | Cell 1 was pushed last. [BFS](../03_bfs/SOLUTION.md) uses a queue and processes 5 first. |
| Does the stack reproduce the exact recursive visit order? | The [recursive version](../01_recursive_dfs/SOLUTION.md) descends immediately. This stack schedules all eligible neighbors first. Both reach the same component. |
| How can we record island areas? | Increment an area counter on every pop. Save the total when that island’s stack empties. |
| Can we avoid the visited grid? | The [in-place version](../04_in_place_dfs_memory_optimization/SOLUTION.md) changes land to water when pushing a cell. |
| What changes if we only need to know whether two land cells are connected? | Start once at the first cell and stop if the second is reached. [Union-find](../05_union_find_disjoint_set/SOLUTION.md) also supports repeated connectivity queries using root comparisons. |

[Back to Number of Islands](../PROBLEM.md)
