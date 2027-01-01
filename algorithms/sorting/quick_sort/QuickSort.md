[Back to Sorting](../README.md)

# Quick Sort

## Problem

Partition around a random pivot and avoid sorting keys equal to it again. Use at most logarithmic call-stack space.

## Solution

Maintain smaller, equal, unknown and larger regions. When a larger value swaps with the end of the unknown region, inspect the replacement before advancing. Only the smaller and larger regions need more work.

```text
[4, 2, 4, 1, 5] with pivot 4 → [2, 1 | 4, 4 | 5] → [1, 2, 4, 4, 5]
```

The shorter side has at most half the elements. Recursing on it and looping on the longer side keeps the stack shallow even for poor pivots. A run of identical keys finishes in one partition.

**Complexity.** The worst case takes O(n²) time and O(log n) auxiliary space.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
from random import randrange


def sort(values: list[int]) -> list[int]:
    """Three-way quicksort with a randomized pivot and bounded stack depth."""
    def partition(start: int, end: int) -> None:
        while end - start > 1:
            pivot = values[randrange(start, end)]
            left = i = start
            right = end
            # Smaller | equal | unexamined | larger. Only [i, right) is unknown.
            while i < right:
                if values[i] < pivot:
                    values[left], values[i] = values[i], values[left]
                    left += 1
                    i += 1
                elif values[i] > pivot:
                    right -= 1
                    values[i], values[right] = values[right], values[i]
                else:
                    i += 1

            # Recurse on the shorter side. Iterate on the longer side.
            if left - start < end - right:
                partition(start, left)
                start = right
            else:
                partition(right, end)
                end = left

    partition(0, len(values))
    return values
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_quick_sort
```
