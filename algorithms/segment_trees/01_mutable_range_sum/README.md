[Back to Segment Trees](../README.md)

# Mutable Range Sum

## Problem

Given a list of integers and commands, replace a value with ("set", index, value) or return the sum over [left, right) with ("sum", left, right). Collect only the query answers.

## Examples

```text
sums([2, 3, 7, 4], [("sum", 1, 4), ("set", 2, 1), ("sum", 0, 4)])  →  [14, 10]
sums([], [("sum", 0, 0)])  →  [0]
```

## Solution

Keep the total for each interval. Addition has identity zero, so empty queries return zero. Replacing a leaf recomputes the sum along one path and leaves unrelated intervals intact.

### First example, step by step

```text
sum [1, 4)    3 + (7 + 4)           = 14
set index 2   [2, 3, 7, 4]          → [2, 3, 1, 4]
sum [0, 4)    (2 + 3) + (1 + 4)     = 10
```

**Complexity.** For n values and q commands, O(n + q log(n + 1)) time for n positive, O(n) working space.

## Python solution

[View the source](./mutable_range_sum.py) · [Shared implementation](../segment_trees.py)

```python
from operator import add

from algorithms.segment_trees.segment_trees import SegmentTree


def sums(values: list[int], commands: list[tuple[str, int, int]]) -> list[int]:
    tree = SegmentTree(values, add, 0)
    result = []
    for command, a, b in commands:
        if command == "sum":
            result.append(tree.query(a, b))
        elif command == "set":
            tree.set(a, b)
        else:
            raise ValueError("Unknown command")
    return result
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/segment_trees/tests.py TestSegmentTrees.test_mutable_range_sum
```
