[Graphs](../../README.md) / [Number of Islands](../PROBLEM.md)

# Number of Islands - Union-Find (Disjoint Set)

Imagine revealing the grid one cell at a time. Each time you reveal land, pretend it is a new island. Then check whether it touches land you have already revealed. Every time you join **two previously separate groups**, reduce the count by one.

A new cell can change the answer in three ways.

| Previously separate neighboring groups | Change | What happened |
| --- | --- | --- |
| Zero | `+1` | A new island appeared. |
| One | `+1 − 1 = 0` | An existing island grew, even if the cell touches it on two sides. |
| Two | `+1 − 1 − 1 = −1` | The new cell bridged two islands. |

This is why `union` returns a Boolean. It tells the caller whether the number of groups actually changed. The entire calculation can be summarized as **islands = land cells processed − successful unions**.

## From a grid to a disjoint set

A disjoint set keeps track of groups that do not overlap. Every land cell belongs to exactly one group. A group's representative is called its **root**. Two cells are connected when `find` returns the same root for both.

The [Union-Find guide](../../../../algorithms/union_find/README.md) introduces these operations on numbered vertices. Its [reusable class](../../../../algorithms/union_find/union_find.py) starts with every vertex counted. Here we allocate a slot for every coordinate, including water, so the island count starts at zero and we add only land. The solution keeps the helpers local so it can run independently on NeetCode.

### Give each cell one ID

Use `cell = i * cols + j`. Each complete row before row `i` contributes `cols` slots. Column `j` gives the offset inside the row. In this five-column grid, `(1, 1)` becomes `1 * 5 + 1 = 6`.

```text
Land and water          IDs of land cells
1 1 0 0 1                0   1   .   .   4
1 1 0 0 0                5   6   .   .   .
0 0 1 0 1                .   .  12   .  14
0 0 1 1 1                .   .  17  18  19

Above cell 6    6 − 5 = 1
Left of cell 6  6 − 1 = 5
```

We scan from left to right, then top to bottom. The upper and left neighbors are already known. The lower and right neighbors will check the same edges later. This handles every shared side exactly once.

The boundary guards matter. Cell 5 is in column zero. Subtracting one would give ID 4, the **last cell of the preceding row**. Those two land cells are on different islands. The check `j > 0` prevents that false connection.

### What the two arrays mean

| Expression | Meaning |
| --- | --- |
| `parent[x]` | The next ID to follow toward a representative. Initially every ID points to itself. |
| `parent[x] == x` | The search has reached a root. |
| `find(x)` | The current representative of the entire group containing `x`. |
| `size[root]` | Number of cells in the group represented by this root. Only entries at current roots are authoritative. |

A parent pointer describes membership. Its destination can be several grid steps away. It does not have to be a neighboring cell.

## Worked Example

Read the land IDs above in row order. Each row of this table starts by counting the cell as a singleton. The last column is the number of islands among **all land seen so far**.

| Cell | After `+1` | What the unions do | Count |
| --- | --- | --- | --- |
| 0 | 1 | No earlier land touches it. | 1 |
| 1 | 2 | Join 1 and 0. Equal sizes keep the first root, 1. | 1 |
| 4 | 2 | No earlier land touches it. | 2 |
| 5 | 3 | The cell above is 0, whose root is 1. Attach 5 to 1. | 2 |
| 6 | 3 | Joining 6 to 1 succeeds. Joining 6 to 5 finds the same root and returns `False`. | 2 |
| 12 | 3 | The diagonal touch with 6 does not count. | 3 |
| 14 | 4 | The cell above it is water. | 4 |
| 17 | 5 | Join 17 to 12, keeping root 17. | 4 |
| 18 | 5 | Attach 18 to the group rooted at 17. | 4 |
| 19 | 5 | Join 19 to 14, then join that group to the group containing 18. Both merges succeed. | 3 |

There are **10 land cells and 7 successful unions**, leaving **3 islands**. Cells 6 and 19 each touch two earlier land cells. Comparing them explains most of the algorithm.

### Cell 6 closes a loop

Before 6 arrives, the path `1 → 0 → 5` already connects its upper and left neighbors. The first call, `union(6, 1)`, adds 6 to that group. The second call compares `find(6)` and `find(5)`. Both return 1. Decrementing again would erase an island that still exists.

### Cell 19 connects two islands

The first call, `union(19, 14)`, creates a two-cell group rooted at 19. For `union(19, 18)`, the two roots are 19 and 17. Their sizes are 2 and 3. The swap inside `union` makes `root_a` the larger root, 17. Then `parent[19] = 17` and `size[17] = 5`. This is **union by size**.

```text
Before the second merge          After the second merge

    17           19                      17
   /  \           |                    /  |  \
  12  18         14                  12  18  19
                                              |
                                             14
```

Only one parent pointer has to change to join these two trees. Cell 14 still points to 19, and following that pointer now leads to 17. The value left in `size[19]` is no longer used because 19 is no longer a root.

### How `find` shortens a path

Suppose we now call `find(14)`. Initially `parent[14]` is 19, and `parent[19]` is 17.

```text
before   14 → 19 → 17     17 points to itself
after    14 ─────→ 17     19 also still points to 17
```

The assignment `parent[x] = parent[parent[x]]` makes 14 point to its grandparent. Then `x = parent[x]` moves the search to 17. This form of path compression is called **path halving**. Future searches follow fewer links. Membership, sizes and the island count stay the same.

## Why the count stays correct

Before the scan, there are no processed land cells and the count is zero. Water changes nothing. Each new land cell creates one singleton, and every successful union replaces two components with one. A failed union leaves the partition unchanged. Once the scan ends, every land cell and every horizontal or vertical land connection has been processed, so the count is exactly the number of islands.

## Python Solution

[View the Python source](./union_find_disjoint_set_solution.py)

```python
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
```

## Time and Space Complexity

Let `N = rows × cols` and let `L` be the number of land cells.

- **Time is `O(N + L α(N))`**, or `O(N α(N))` in the worst case over grids. Initialization and the scan cost `O(N)`. Each land cell tries at most two unions. Union by size and path halving give amortized `O(α(N))` per operation, where the inverse Ackermann function grows extremely slowly.
- **Extra space is `O(N)`** for the parent and size arrays. The input grid is preserved. Both helpers use loops, so there is no recursive call stack.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why call `find` on both arguments? | Their immediate parents may differ even when they share a root. Linking roots also keeps each entire group together. |
| Why attach the smaller tree to the larger one? | Whenever a node gains a level through a merge, its group at least doubles in size. This limits tree height even before path halving. |
| Could we count the roots at the end? | Yes. Count only land IDs that point to themselves. Counting every root would include the unused water slots. |
| Do we need to change the grid? | No. The parent and size arrays hold the connectivity information. [In-place DFS](../04_in_place_dfs_memory_optimization/SOLUTION.md) is an alternative when memory is tight and the caller permits changes to the grid. |
| When would you choose this over a traversal? | For one static grid, [BFS](../03_bfs/SOLUTION.md) or [iterative DFS](../02_iterative_dfs_stack/SOLUTION.md) is straightforward. Union-find is useful when land arrives over time and a count is needed after each addition. |
| What changes if land appears in arbitrary order? | Track active cells, ignore duplicate additions and check all four active neighbors. Any of them may have arrived first. |
| Can the same structure remove land? | A removal can split one group into several. Ordinary union-find cannot undo that split directly. A fresh traversal can recompute the affected component. |

[Back to Number of Islands](../PROBLEM.md)
