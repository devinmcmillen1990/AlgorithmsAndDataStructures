[Back to Searching](../README.md)

# Interpolation Search

## Problem

Given a nondecreasing list of integers and a target, return its first index or −1 if it is absent. For [1, 3, 5, 5, 5, 9, 12, 15] and target 5, return 2.

## Solution

Estimate the target’s fractional position between the endpoint values. A match at the left endpoint also handles a constant interval before division. If a matching probe has an equal predecessor, keep looking left.

```text
Estimate floor((5 − 1) × 7 / (15 − 1)) = 2. Its predecessor is 3.
```

The expected bound assumes roughly uniform distinct keys. Long duplicate runs and a single very distant outlier can make the probe advance one position at a time.

**Complexity.** Worst-case time is O(n). Auxiliary space is O(1).

## Python solution

[View the source](./search.py) · [Shared cases](../test_cases.json)

```python
def search(values: list[int], target: int) -> int:
    """Estimate a position using the endpoint values of a sorted list."""
    left, right = 0, len(values) - 1
    while left <= right and values[left] <= target <= values[right]:
        if values[left] == target:
            return left
        # Now values[left] < target <= values[right], so the divisor is positive.
        span = values[right] - values[left]
        probe = left + (target - values[left]) * (right - left) // span
        if values[probe] < target:
            left = probe + 1
        elif values[probe] > target:
            right = probe - 1
        elif values[probe - 1] < target:
            return probe
        else:
            right = probe - 1
    return -1
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/searching/tests.py TestSearching.test_interpolation_search
```
