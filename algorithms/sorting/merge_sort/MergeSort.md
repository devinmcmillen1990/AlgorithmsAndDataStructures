[Back to Sorting](../README.md)

# Merge Sort

## Problem

Merge neighboring sorted runs until the entire array is ordered. Preserve the arrival order of ties.

## Solution

Start with runs of length one. Repeatedly merge two runs into a shared buffer, choosing the left element on equality. Swap the roles of the two buffers after each pass.

```text
[4, 1, 3, 2] → [1, 4 | 2, 3] → [1, 2, 3, 4]
```

Every pass writes all n values. Doubling the run width takes ceiling(log₂ n) passes. The last run may have no partner.

**Complexity.** The worst case takes O(n log n) time and O(n) auxiliary space.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
def sort(values: list[int]) -> list[int]:
    """Merge sorted runs of widths 1, 2, 4, ... using one shared buffer."""
    n = len(values)
    source, target = values, [0] * n
    width = 1
    while width < n:
        for start in range(0, n, 2 * width):
            mid = min(start + width, n)
            end = min(start + 2 * width, n)
            left, right = start, mid
            for out in range(start, end):
                # On a tie take the earlier run first, preserving equal-key order.
                if right == end or (left < mid and source[left] <= source[right]):
                    target[out] = source[left]
                    left += 1
                else:
                    target[out] = source[right]
                    right += 1
        source, target = target, source
        width *= 2

    if source is not values:
        values[:] = source
    return values
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_merge_sort
```
