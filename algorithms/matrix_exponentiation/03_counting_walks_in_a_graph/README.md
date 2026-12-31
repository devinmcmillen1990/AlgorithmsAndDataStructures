[Back to Matrix Exponentiation](../README.md)

# Counting Walks in a Graph

## Problem

Count the walks from a starting vertex to a destination using **exactly** `steps` edges. A walk may revisit vertices and edges. Parallel edges count as separate choices.

Suppose A has a loop back to itself and an edge to B. B has one edge back to A. How many walks go from A to B in three steps?

```mermaid
flowchart LR
    A((A)) --> A
    A --> B((B))
    B --> A
```

## Build one step

Store the number of ways to reach each vertex in a column. Start at A, so the initial column is `[1, 0]`. Each edge transfers the count at its source to its destination.

**Columns are sources and rows are destinations.** In Python, `graph[v][u]` counts edges from `u` to `v`. For example, the entry in row B and column A counts edges from A to B.

```text
                from A   from B
       to A       1        1       A receives walks from A and B
       to B       1        0       B receives walks only from A

            [ 1  1 ]       [ a ]       [ a + b ]
            [ 1  0 ]   ×   [ b ]   =   [   a   ]
```

This is the same update as [Fibonacci](../01_nth_fibonacci/README.md). Here the entries count walks ending at A and B.

## Worked example

| Edges taken | Ending at A | Ending at B | Notes |
| --- | --- | --- | --- |
| 0 | 1 | 0 | The empty walk stays at A. |
| 1 | 1 | 1 | Take the loop or go to B. |
| 2 | 2 | 1 | Both previous destinations can reach A. Only A can reach B. |
| 3 | 3 | 2 | The two walks that ended at A can each extend to B. |

The two qualifying walks are `A → A → A → B` and `A → B → A → B`. The one-edge walk `A → B` is too short.

```text
     G³          start at A        after 3 edges
  [ 3  2 ]         [ 1 ]              [ 3 ]
  [ 2  1 ]    ×    [ 0 ]          =   [ 2 ]
```

Starting at a single vertex selects its column in `G^steps`. Read the destination row of that column with `walks[end][start]`. At zero steps, the identity gives one walk from a vertex to itself and zero to any other vertex.

[Explore the walk counts](../explorer.html#walks)

## Check the direction on a one-way graph

The first matrix is symmetric, so it hides a row and column mix-up. Try a graph with two edges from A to B, three from B to C, and a single direct edge from A to C.

```mermaid
flowchart LR
    A((A)) -->|2 edges| B((B))
    B -->|3 edges| C((C))
    A -->|1 edge| C
```

```text
        from A  B  C                 from A  B  C
   to A [ 0  0  0 ]             to A [ 0  0  0 ]
   to B [ 2  0  0 ]    square   to B [ 0  0  0 ]
   to C [ 1  3  0 ]    ─────▶   to C [ 6  0  0 ]
```

For two edges from A to C, take row C times column A. The answer is `1·0 + 3·2 + 0·1 = 6`. Each of the two edges to B can be followed by any of three edges to C. The reverse direction has zero walks. If your adjacency matrix stores sources in rows, transpose it before passing it to this function.

## Python solution

[View the source](./counting_walks_in_a_graph.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power


def count_walks(graph: list[list[int]], start: int, end: int, steps: int) -> int:
    """Count walks of exactly steps edges. graph[v][u] counts edges from u to v."""
    for name, vertex in (("start", start), ("end", end)):
        if type(vertex) is not int:
            raise TypeError(f"{name} must be an integer vertex index")
        if not 0 <= vertex < len(graph):
            raise ValueError(f"{name} is outside the graph")

    for row in graph:
        for count in row:
            if type(count) is not int:
                raise TypeError("Edge counts must be integers")
            if count < 0:
                raise ValueError("Edge counts must be nonnegative")

    # Column start gives the counts from that vertex to every destination.
    # At zero steps the identity counts one way to stay at the start.
    walks = matrix_power(graph, steps)
    return walks[end][start]
```

For `V` vertices and positive `steps`, dense matrix exponentiation takes `O(V³ log(steps + 1))` arithmetic operations and `O(V²)` matrix entries. For several queries with the same graph and length, compute the power once and read different entries.

## Running the tests

From the repository root, run the [walk-counting tests](./tests.py).

```shell
python algorithms/matrix_exponentiation/03_counting_walks_in_a_graph/tests.py
```
