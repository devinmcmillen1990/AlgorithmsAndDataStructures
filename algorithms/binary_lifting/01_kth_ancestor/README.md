[Back to Binary Lifting](../README.md)

# Kth Ancestor

## Problem

A rooted tree has nodes 0 through n − 1. Each parent entry names the parent or −1 for the root. For each (node, k), return the ancestor k edges up, or −1 if it does not exist. A zero-step query returns the node itself. Assume nonnegative integer k.

## Examples

```text
ancestors([-1, 0, 0, 1], [(3, 2), (3, 3), (2, 0)])  →  [0, -1, 2]
ancestors([-1], [(0, 10**18)])  →  [-1]
```

## Solution

Stop lifting as soon as an ancestor is missing. No simple tree path reaches n edges, so even an enormous query needs only a table covering n − 1 steps. In the first example, 3 goes through 1 to 0, then runs out of ancestors.

### First example, step by step

```text
parent pointers   3 → 1 → 0 → −1       2 → 0 → −1
(3, 2)            one two-edge jump lands at 0
(3, 3)            one edge to 1, then two more reach −1
(2, 0)            no jump, so stay at 2
```

**Complexity.** Build O(n log(n + 1)) time and space. Each query takes O(log(n + 1)) time, plus the result list.

## Python solution

[View the source](./kth_ancestor.py) · [Shared implementation](../binary_lifting.py)

```python
from algorithms.binary_lifting.binary_lifting import JumpTable


def ancestors(parent: list[int], queries: list[tuple[int, int]]) -> list[int]:
    table = JumpTable(parent, len(parent))
    return [table.jump(v, k) if k < len(parent) else -1 for v, k in queries]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/binary_lifting/tests.py TestBinaryLifting.test_kth_ancestor
```
