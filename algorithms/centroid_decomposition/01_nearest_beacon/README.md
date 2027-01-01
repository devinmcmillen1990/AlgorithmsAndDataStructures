[Back to Centroid Decomposition](../README.md)

# Nearest Active Beacon

## Problem

Initially no vertex has a beacon. Process ("on", vertex) to switch a beacon on permanently and ("ask", vertex) to report the distance to the nearest active beacon, or −1 if none exist.

## Examples

```text
nearest(3, [(0, 1), (1, 2)], [("ask", 0), ("on", 2), ("ask", 0)])  →  [-1, 2]
nearest(1, [], [("on", 0), ("ask", 0)])  →  [0]
```

## Solution

Store the shortest known beacon distance at each centroid. A query adds its own distance to each stored minimum. A detour can only overestimate the distance. At the centroid separating the query and its closest beacon, the path is exact.

### First example, step by step

```text
tree       0 — 1 — 2       first center = 1
ask 0      no active beacon                         → −1
on 2       save distance 0 at 2 and distance 1 at 1
ask 0      distance to center 1 + best there = 1 + 1 → 2
```

**Complexity.** Build O(n log(n + 1)) time and space. Each activation or query costs O(log(n + 1)).

## Python solution

[View the source](./nearest_beacon.py) · [Shared implementation](../centroid_decomposition.py)

```python
from algorithms.centroid_decomposition.centroid_decomposition import decompose


def nearest(n: int, edges: list[tuple[int, int]], events: list[tuple[str, int]]) -> list[int]:
    paths = decompose(n, edges)
    best = [n] * n
    answers = []
    for op, v in events:
        if op == "on":
            for c, d, _ in paths[v]:
                best[c] = min(best[c], d)
        elif op == "ask":
            distance = min(d + best[c] for c, d, _ in paths[v])
            answers.append(distance if distance < n else -1)
        else:
            raise ValueError("Unknown event")
    return answers
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/centroid_decomposition/tests.py TestCentroidDecomposition.test_nearest_beacon
```
