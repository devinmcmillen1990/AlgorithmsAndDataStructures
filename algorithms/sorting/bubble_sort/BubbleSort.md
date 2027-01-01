[Back to Sorting](../README.md)

# Bubble Sort

## Problem

A row of sensors can exchange readings only with neighbors. Return the readings in increasing order and stop as soon as a pass makes no exchanges.

## Solution

Compare each neighboring pair. Swap only when the left value is larger. After a pass, everything beyond the last exchange is already in its final position. A pass with no swaps certifies that the row is sorted.

```text
[4, 1, 3, 2] → [1, 3, 2, 4] → [1, 2, 3, 4]
```

An inverted adjacent pair must cross at some point. Every swap removes one inversion, so the number of adjacent swaps is minimal. Scanning for them can still take quadratic time.

**Complexity.** The worst case takes O(n²) time and O(1) auxiliary space.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
def sort(values: list[int]) -> list[int]:
    """Sort in place and return the input list."""
    end = len(values) - 1
    while end > 0:
        last_swap = 0
        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                last_swap = i
        # No pair beyond the last swap can still be out of order.
        end = last_swap
    return values
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_bubble_sort
```
