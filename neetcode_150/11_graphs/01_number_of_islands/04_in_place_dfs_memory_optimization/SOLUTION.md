[Graphs](../../README.md) / [Number of Islands](../PROBLEM.md)

# Number of Islands - In-Place DFS

Use the grid itself to remember which land cells have been discovered. As soon as a cell joins the stack, change its value from `'1'` to `'0'`. Every later visit can treat original water and processed land the same way. This saves the separate `seen` grid used by [iterative DFS](../02_iterative_dfs_stack/SOLUTION.md).

The stack stores coordinates, so changing a cell to water does not discard its work. When the cell is popped, examine its **neighbors**. The current cell was already marked when it was pushed. Starting a search on any remaining `'1'` therefore counts a new island.

## Worked Example

The [example grid](../PROBLEM.md) changes after each search. Each column below shows the entire grid after the corresponding stack has emptied.

```text
original      after (0,0)   after (0,4)   after (2,2)
11001         00001         00000         00000
11000         00000         00000         00000
00101         00101         00101         00000
00111         00111         00111         00000

count 0       count 1       count 2       count 3
```

Starting at `(0, 0)` clears the square. Starting at `(0, 4)` clears just one cell. The search from `(2, 2)` follows the bottom row to reach `(2, 4)`. All land is gone and the answer is **3**.

## What the caller sees

This solution **modifies the caller's grid**. A second call with the same grid returns zero. To preserve the input, pass `[row.copy() for row in grid]`. A shallow copy of the outer list alone would still share the rows. Copying every row costs the same order of memory as a visited grid, so consider a solution that preserves the input when that matters.

## Python Solution

[View the Python source](./in_place_dfs_memory_optimization_solution.py)

```python
from typing import List


class InPlaceDfsMemoryOptimizationSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        count = 0

        def dfs(r: int, c: int) -> None:
            stack = [(r, c)]
            grid[r][c] = '0'
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    if grid[nr][nc] == '1':
                        # The grid doubles as the visited set. Mark before pushing.
                        grid[nr][nc] = '0'
                        stack.append((nr, nc))

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    count += 1
                    dfs(i, j)
        return count
```

## Time and Space Complexity

For `N = rows × cols`, the scan and traversal take **`O(N)` time**. Each land cell is pushed and popped once. Marking visited cells takes **`O(1)` additional storage** in the grid, but the explicit stack can still hold **`O(N)` entries**. Total auxiliary space is **`O(N)`** in the worst case.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why erase a cell before expanding it? | Two neighbors could otherwise push the same cell. Saving its coordinates first lets us explore it later. |
| Could this use recursion? | Yes. A long connected path can exceed Python’s recursion limit. The explicit stack avoids that risk. The [recursive solution](../01_recursive_dfs/SOLUTION.md) limits the number of active calls. |
| Can we restore the grid afterward? | Use a distinct temporary marker for visited land, then change those markers back to land in a final pass. Using zero alone loses the distinction between land and water. |
| Can BFS use the same optimization? | Yes. [BFS](../03_bfs/SOLUTION.md) can mark land when it enters the queue. |
| When is this approach inappropriate? | If the grid is read-only or later code needs the original cells, use a separate visited structure or [union-find](../05_union_find_disjoint_set/SOLUTION.md). |

[Back to Number of Islands](../PROBLEM.md)
