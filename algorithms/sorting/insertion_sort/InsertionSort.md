[Back to Sorting](../README.md)

# Insertion Sort

## Problem

A new reading arrives at the end of a sorted prefix. Restore sorted order in place after each arrival.

## Solution

Save the arriving value. Shift every larger neighbor to the right, then fill the gap. Stopping at equality keeps older equal values first.

```text
[1, 3, 6] + 2 → [1, 3, 6, 6] → [1, 3, 3, 6] → [1, 2, 3, 6]
```

Each shift removes one inversion. With I inversions the work is O(n + I), which is linear when very few pairs are out of order.

**Complexity.** The worst case takes O(n²) time and O(1) auxiliary space.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
def sort(values: list[int]) -> list[int]:
    """Insert each value into the sorted prefix."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        while j and values[j - 1] > current:
            values[j] = values[j - 1]
            j -= 1
        values[j] = current
    return values
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_insertion_sort
```
