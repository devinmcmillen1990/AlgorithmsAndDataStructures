[Back to Searching](../README.md)

# Ternary Search

## Problem

Given a nondecreasing list of integers and a target, return its first index or −1 if it is absent. For [1, 3, 5, 5, 5, 9, 12, 15] and target 5, return 2.

## Solution

Split a half-open interval using two probe positions. Keep the first third when its end is at least the target. Otherwise discard that third and use the second probe to choose between the other two.

```text
Probe indices 2 and 5. The first value equals 5, so retain 2 as the upper bound. Both earlier values are smaller.
```

This is ordered lookup with two probes. Binary search usually needs fewer comparisons. A different use of ternary search finds the peak of a unimodal function.

**Complexity.** Worst-case time is O(log n). Auxiliary space is O(1).

## Python solution

[View the source](./search.py) · [Shared cases](../test_cases.json)

```python
def search(values: list[int], target: int) -> int:
    """Narrow a sorted interval with two probes per round."""
    left, right = 0, len(values)
    while left < right:
        third = (right - left) // 3
        first, second = left + third, right - 1 - third
        # Treat equality as an upper bound so equal runs crossing a probe survive.
        if values[first] >= target:
            right = first
        elif values[second] < target:
            left = second + 1
        else:
            left, right = first + 1, second
    return left if left < len(values) and values[left] == target else -1
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/searching/tests.py TestSearching.test_ternary_search
```
