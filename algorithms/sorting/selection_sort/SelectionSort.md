[Back to Sorting](../README.md)

# Selection Sort

## Problem

Reorder a list in place with at most n − 1 swaps. Positions already finalized must never change again.

## Solution

Scan the unfinished suffix to find its smallest value. Swap it into the first unfinished position. Each pass fixes at least one more position.

```text
[3, 4, 1, 2] → [1, 4, 3, 2] → [1, 2, 3, 4]
```

The swap bound is useful when writes are expensive. Every suffix still needs a full scan. Moving a distant key across equal values may change their order.

**Complexity.** The worst case takes O(n²) time and O(1) auxiliary space.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
def sort(values: list[int]) -> list[int]:
    """Place the smallest remaining value at each position."""
    for start in range(len(values) - 1):
        smallest = start
        for i in range(start + 1, len(values)):
            if values[i] < values[smallest]:
                smallest = i
        if smallest != start:
            values[start], values[smallest] = values[smallest], values[start]
    return values
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_selection_sort
```
