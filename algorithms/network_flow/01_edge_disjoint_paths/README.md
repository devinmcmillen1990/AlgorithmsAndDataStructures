[Back to Network Flow](../README.md)

# Edge-Disjoint Paths

## Problem

Find the maximum number of directed routes from vertex 0 to vertex n − 1 that share no edge. Routes may share vertices. Each listed arc is distinct and n is at least two.

## Examples

```text
routes(4, [(0, 1), (1, 3), (0, 2), (2, 3)])  →  2
routes(3, [(0, 1)])  →  0
```

## Solution

Assign unit capacity to each directed edge. Any set of valid paths is a feasible flow. Conversely an integer flow can be split into paths and cycles. Discarding the cycles leaves one route per unit, with no edge used twice.

### First example, step by step

```text
    1
  ↗   ↘       0 → 1 → 3 consumes one unit
0       3
  ↘   ↗       0 → 2 → 3 consumes one unit
    2

Only two arcs leave 0, so no third route is possible.
```

**Complexity.** O(n²m) general Dinic bound for m arcs, with O(n + m) space.

## Python solution

[View the source](./edge_disjoint_paths.py) · [Shared implementation](../network_flow.py)

```python
from algorithms.network_flow.network_flow import max_flow


def routes(n: int, arcs: list[tuple[int, int]]) -> int:
    edges = [(u, v, 1) for u, v in arcs]
    return max_flow(n, edges, 0, n - 1)[0]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/network_flow/tests.py TestNetworkFlow.test_edge_disjoint_paths
```
