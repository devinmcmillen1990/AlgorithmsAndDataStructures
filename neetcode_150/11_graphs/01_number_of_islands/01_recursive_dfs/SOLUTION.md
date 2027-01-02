[Graphs](../../README.md) / [Number of Islands](../PROBLEM.md)

# Number of Islands - Recursive DFS

Scan the grid in row order. When a cell contains land and `seen[i][j]` is false, no previous search has reached it. Start one depth-first search (DFS) there and increment the count once. Every other cell this search reaches belongs to that same island.

Each call examines the neighbors above, below, to the left and to the right. Before descending into a neighbor, mark it as seen. If the next call looks back toward the cell it just came from, that cell is already marked. Water, out-of-bounds coordinates and previously discovered land end a branch.

## Worked Example

Use the grid from the [problem](../PROBLEM.md). The numbers below are cell IDs in row order, `row * 5 + column`. The implementation stores coordinates directly.

```text
 0   1   .   .   4
 5   6   .   .   .
 .   .  12   .  14
 .   .  17  18  19
```

| New start | Order of first visits | Count after returning |
| --- | --- | --- |
| 0 | `0 → 5 → 6 → 1` | 1 |
| 4 | `4` | 2 |
| 12 | `12 → 17 → 18 → 19 → 14` | 3 |

At cell 0 the search tries down before right. It reaches cell 1 by following the other three sides of the square. By the time the original call tries its right neighbor, cell 1 is already marked. The outer scan also skips it. The only increment for this square happened at cell 0.

## Handling long paths in Python

A narrow island can wind through thousands of cells. Each recursive call waits for its child to return, so a plain recursive DFS can exceed Python's recursion limit on a valid grid.

This implementation uses a local depth budget of 256 calls. At that depth, it marks any newly discovered neighbor and saves its coordinates in `pending`. Once the active calls return, the loop resumes each saved branch at depth one. The budget is an implementation choice. It never limits the size of an island.

The important detail is **when** the outer scan resumes. It waits for `pending` to empty, so every reachable cell is marked before a new island can be counted. The interpreter's recursion limit stays unchanged.

## Python Solution

[View the Python source](./recursive_dfs_solution.py)

```python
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
```

## Time and Space Complexity

Let `N = rows × cols`.

- **Time is `O(N)`.** The outer scan checks every cell. Each land cell is discovered once and its four neighbors are examined once.
- **Extra space is `O(N)`.** The `seen` grid uses one entry per cell. The deferred work can also use up to `O(N)` space. The recursive depth is capped at 256. The input is preserved.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why can we count the island before finishing the search? | A previous search would have marked this cell if it belonged to an island already counted. Starting from unseen land identifies a new component. |
| Why mark a deferred neighbor immediately? | Another path might reach it before the pending branch runs. Marking it now schedules its expansion exactly once. |
| Can we remove recursion entirely? | Yes. [Iterative DFS](../02_iterative_dfs_stack/SOLUTION.md) puts every pending cell on an explicit stack. |
| Could we avoid allocating `seen`? | Yes. If the caller permits mutation, [in-place DFS](../04_in_place_dfs_memory_optimization/SOLUTION.md) marks visited land in the grid itself. |
| How would diagonal connections change the solution? | Include the four diagonal offsets in the neighbor loop. The same visited checks and counting rule still apply. |

[Back to Number of Islands](../PROBLEM.md)
