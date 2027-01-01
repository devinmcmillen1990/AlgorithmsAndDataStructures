[Back to Network Flow](../README.md)

# Research Grants

## Problem

A lab can accept any subset of projects. Each has a signed net value. A pair (a, b) requires the lab to take b whenever it takes a. Shared prerequisites are paid for once and dependencies may form cycles. Find the greatest total value, including the option of taking nothing.

## Examples

```text
grant_value([6, 5, -8], [(0, 2), (1, 2)])  →  3
grant_value([4, -9], [(0, 1)])  →  0
```

## Solution

Turn lost profits and accepted costs into cut capacities. A positive project gets an edge from the source. A negative one gets an edge to the sink. Place accepted projects on the source side. An edge from a to b with capacity greater than all positive value prevents breaking a dependency. Subtracting the cheapest cut from all positive value gives the optimum.

### First example, step by step

```text
accepted projects        net value
none                         0
0 and prerequisite 2       6 − 8 = −2
1 and prerequisite 2       5 − 8 = −3
0, 1 and prerequisite 2    6 + 5 − 8 = 3
```

**Complexity.** For n projects and m dependencies use O((n + 2)²(n + m + 1)) time and O(n + m) space.

## Python solution

[View the source](./research_grants.py) · [Shared implementation](../network_flow.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.network_flow.network_flow import max_flow


def grant_value(values: list[int], requires: list[tuple[int, int]]) -> int:
    source = len(values)
    sink = source + 1
    profit = sum(v for v in values if v > 0)
    edges = []
    for i, v in enumerate(values):
        if v > 0:
            edges.append((source, i, v))
        elif v < 0:
            edges.append((i, sink, -v))
    for a, b in requires:
        if not (0 <= a < source and 0 <= b < source):
            raise ValueError("Unknown project")
        edges.append((a, b, profit + 1))
    lost, _ = max_flow(sink + 1, edges, source, sink)
    return profit - lost


def main() -> None:
    print(grant_value([6, 5, -8], [(0, 2), (1, 2)]))
    print(grant_value([4, -9], [(0, 1)]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/network_flow/tests.py TestNetworkFlow.test_research_grants
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/network_flow/03_research_grants/research_grants.py
```

```text
3
0
```
