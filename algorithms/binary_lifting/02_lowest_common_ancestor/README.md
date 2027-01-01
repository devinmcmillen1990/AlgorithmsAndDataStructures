[Back to Binary Lifting](../README.md)

# Lowest Common Ancestor

## Problem

For each pair of nodes, find the deepest ancestor shared by both. A node can be its own ancestor. Node 0 is the root with parent −1 and each other parent has a smaller index than its child.

## Examples

```text
common_ancestors([-1, 0, 0, 1, 1], [(3, 4), (2, 4)])  →  [1, 0]
common_ancestors([-1, 0, 1], [(2, 0), (1, 1)])  →  [0, 1]
```

## Solution

Lift the deeper node to the same depth as the other. If they still differ, try simultaneous jumps from longest to shortest. Take a jump only if the destinations differ. This keeps both nodes strictly below their first shared ancestor. When no jump remains, their immediate parent is the answer.

### First example, step by step

```text
      0
     / \
    1   2       3 and 4 have equal depth and share parent 1.
   / \          For 2 and 4, lift 4 to 1 first.
  3   4         Now 2 and 1 share parent 0.
```

**Complexity.** O(n log(n + 1)) preprocessing time and storage, then O(log(n + 1)) time per pair.

## Python solution

[View the source](./lowest_common_ancestor.py) · [Shared implementation](../binary_lifting.py)

```python
from algorithms.binary_lifting.binary_lifting import JumpTable


def common_ancestors(parent: list[int], pairs: list[tuple[int, int]]) -> list[int]:
    if not parent or parent[0] != -1:
        raise ValueError("Node zero must be the root")
    depth = [0] * len(parent)
    for node in range(1, len(parent)):
        if not 0 <= parent[node] < node:
            raise ValueError("Parents must precede their children")
        depth[node] = depth[parent[node]] + 1

    table = JumpTable(parent, len(parent))
    answers = []
    for a, b in pairs:
        if depth[a] < depth[b]:
            a, b = b, a
        a = table.jump(a, depth[a] - depth[b])
        if a != b:
            for row in reversed(table.rows):
                # At equal depths an overshoot sends both nodes to -1.
                if row[a] != row[b]:
                    a, b = row[a], row[b]
            a = parent[a]
        answers.append(a)
    return answers
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/binary_lifting/tests.py TestBinaryLifting.test_lowest_common_ancestor
```
