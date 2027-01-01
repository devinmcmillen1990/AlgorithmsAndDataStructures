[Back to Segment Trees](../README.md)

# Editable Transformation Pipeline

## Problem

Each stage maps x to a · x + b modulo 1,000,000,007. Commands ("set", i, a, b) replace a stage. Commands ("run", left, right, x) apply stages in [left, right) from left to right starting at x. Return every result modulo 1,000,000,007, including x itself when the interval is empty.

## Examples

```text
pipeline([(2, 0), (1, 1)], [("run", 0, 2, 3)])  →  [7]
pipeline([(1, 0)], [("set", 0, 3, 1), ("run", 0, 1, 2)])  →  [7]
```

## Solution

Store a composed function as two coefficients. Applying (a, b) and then (c, d) gives (ca, cb + d). Reversing the order changes the constant term. For input 3, doubling then adding one gives 7, while adding one then doubling gives 8.

### First example, step by step

```text
x = 3           stage 0         stage 1
   3    ───▶    2·3 = 6   ───▶  6 + 1 = 7

merged stage    (1·2, 1·0 + 1) = (2, 1)
one lookup      2·3 + 1 = 7
```

**Complexity.** O(n + q log(n + 1)) time for n positive and O(n) working space.

## Python solution

[View the source](./affine_pipeline.py) · [Shared implementation](../segment_trees.py)

```python
from algorithms.segment_trees.segment_trees import SegmentTree


MOD = 1_000_000_007
Stage = tuple[int, int]


def compose(first: Stage, second: Stage) -> Stage:
    a, b = first
    c, d = second
    return c * a % MOD, (c * b + d) % MOD


def pipeline(stages: list[Stage], commands: list[tuple[str, int, int, int]]) -> list[int]:
    tree = SegmentTree(stages, compose, (1, 0))
    results = []
    for op, i, j, x in commands:
        if op == "set":
            tree.set(i, (j, x))
        elif op == "run":
            a, b = tree.query(i, j)
            results.append((a * x + b) % MOD)
        else:
            raise ValueError("Unknown command")
    return results
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/segment_trees/tests.py TestSegmentTrees.test_affine_pipeline
```
