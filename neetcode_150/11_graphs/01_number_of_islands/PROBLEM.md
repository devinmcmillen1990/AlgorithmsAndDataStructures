[Back to Graphs](../README.md)

# Number of Islands

[View this problem on NeetCode](https://neetcode.io/problems/count-number-of-islands/question?list=neetcode150)

**Topics** Graphs, Connected Components, Depth-First Search, Breadth-First Search, Union-Find

Given a rectangular grid of characters, return the number of separate islands. Land is `'1'` and water is `'0'`. You can walk between land cells that share an edge. Touching at a corner does not connect two islands. Land can reach the edge of the grid.

Think of each land cell as a vertex. An edge connects two land cells that share a side. One island is one **connected component** of this graph.

## Examples

All five walkthroughs use the same grid. Each letter on the right identifies one island. Dots represent water.

```text
    grid                          islands
    0 1 2 3 4                     0 1 2 3 4
0   1 1 0 0 1                 0   A A . . B
1   1 1 0 0 0                 1   A A . . .
2   0 0 1 0 1                 2   . . C . C
3   0 0 1 1 1                 3   . . C C C
```

The answer is **3**. The square A has several paths between its cells. B is a single isolated cell. The two upper tips of C connect through the bottom row. A and C meet only diagonally.

| Grid written one string per row | Output | Why |
| --- | --- | --- |
| `["10", "01"]` | `2` | The cells touch at a corner. |
| `["101", "111"]` | `1` | The last row joins both pieces of land. |
| `["111", "101", "111"]` | `1` | The lake is surrounded by connected land. |
| `["000", "000"]` | `0` | There is no land. |

## Constraints

- The NeetCode input has 1 to 100 rows and 1 to 100 columns.
- Pass a list of rows, each a list of characters. For example, `[list("10"), list("01")]`.
- The repository also checks `[]` and `[[]]` as defensive cases. Both return integer `0`.

## Solutions

Let `N = rows × cols`. The final column describes the caller's grid after the function returns.

| Solution | How it counts islands | Time | Extra space | Input |
| --- | --- | --- | --- | --- |
| [Recursive DFS](./01_recursive_dfs/SOLUTION.md) | Follow one branch at a time and resume deep branches later. | `O(N)` | `O(N)` | Preserved |
| [Iterative DFS with a Stack](./02_iterative_dfs_stack/SOLUTION.md) | Process the most recently discovered cell first. | `O(N)` | `O(N)` | Preserved |
| [Breadth-First Search](./03_bfs/SOLUTION.md) | Visit cells in increasing distance from the start of each island. | `O(N)` | `O(N)` | Preserved |
| [In-Place DFS](./04_in_place_dfs_memory_optimization/SOLUTION.md) | Turn visited land into water to avoid a separate visited grid. | `O(N)` | `O(N)` worst case | All water |
| [Union-Find (Disjoint Set)](./05_union_find_disjoint_set/SOLUTION.md) | Count land cells and subtract successful merges. | `O(N α(N))` amortized | `O(N)` | Preserved |

The first four count **starts of searches**. Union-find counts **groups remaining after merges**. Its factor `α(N)` is the inverse Ackermann function, which grows extremely slowly.

## Running the Python Tests

From the `neetcode_150` folder, run the [test suite](./tests.py).

```shell
python 11_graphs/01_number_of_islands/tests.py
```

Each solution gets fresh rows for every case in [test_cases.json](./test_cases.json), plus three generated `100 × 100` grids. A solid grid and a long winding path each form one island. A checkerboard has 5,000 isolated land cells. The tests also verify the return type and each solution's input behavior.
