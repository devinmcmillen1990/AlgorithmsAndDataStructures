[Back to Searching](../README.md)

# Binary Search

## Problem

Given a nondecreasing list of integers and a target, return its first index or −1 if it is absent. For [1, 3, 5, 5, 5, 9, 12, 15] and target 5, return 2.

## Solution

Keep the first possible insertion position between left and right. A smaller probe discards the entire left half, including the probe. On equality keep the probe as the upper boundary. Check the resulting position for an exact match.

```text
Probe indices 4 → 2 → 1. The boundaries meet at 2.
```

Halving the interval gives a worst-case optimal number of comparisons up to a constant factor for sorted comparison search.

**Complexity.** Worst-case time is O(log n). Auxiliary space is O(1).

## Python solution

[View the source](./search.py) · [Shared cases](../test_cases.json)

```python
def search(values: list[int], target: int) -> int:
    """Find the first target in a nondecreasing list."""
    left, right = 0, len(values)
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            # Equality may still have an earlier match.
            right = mid
    return left if left < len(values) and values[left] == target else -1
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/searching/tests.py TestSearching.test_binary_search
```
