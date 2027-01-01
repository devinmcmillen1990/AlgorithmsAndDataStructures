[Back to Network Flow](../README.md)

# Cover the Most Shifts

## Problem

Each worker lists the zero-based shifts they can cover. Each worker can take at most one shift, and each shift needs one worker. Return the maximum number covered.

## Examples

```text
matching([[0, 1], [0]], 2)  →  2
matching([[0], [0], []], 1)  →  1
```

## Solution

Use unit capacities on source-to-worker, worker-to-shift and shift-to-sink arcs. Reverse arcs let a worker who can do either shift move to a different shift when a less flexible worker arrives. This is why the first example can fill both shifts.

### First example, step by step

```text
first path     source → worker 0 → shift 0 → sink
second path    source → worker 1 → shift 0 → worker 0 → shift 1 → sink
                                  └── reverse edge ──┘
final pairs    worker 1 → shift 0, worker 0 → shift 1
```

**Complexity.** This unit network takes O(E √V) time and O(V + E) space, counting all worker, shift and terminal vertices and arcs.

## Python solution

[View the source](./shift_matching.py) · [Shared implementation](../network_flow.py)

```python
from algorithms.network_flow.network_flow import max_flow


def matching(options: list[list[int]], shifts: int) -> int:
    workers = len(options)
    if shifts < 0 or any(not 0 <= s < shifts for row in options for s in row):
        raise ValueError("Unknown shift")
    source = workers + shifts
    sink = source + 1
    edges = [(source, w, 1) for w in range(workers)]
    edges.extend((w, workers + s, 1) for w, row in enumerate(options) for s in row)
    edges.extend((workers + s, sink, 1) for s in range(shifts))
    return max_flow(sink + 1, edges, source, sink)[0]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/network_flow/tests.py TestNetworkFlow.test_shift_matching
```
