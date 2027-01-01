[Back to Searching](../README.md)

# Exponential Search

## Problem

Given a nondecreasing list of integers and a target, return its first index or −1 if it is absent. For [1, 3, 5, 5, 5, 9, 12, 15] and target 5, return 2.

## Solution

Check positions 0, 1, 2, 4, 8 and so on until a probe reaches the target or the end of the list. Binary search the bracket including its upper probe.

```text
Probe indices 0 → 1 → 2. Only index 2 remains in the bracket.
```

When the insertion position is p, the cost is O(log(p + 2)). A small p stays cheap even in an enormous array.

**Complexity.** Worst-case time is O(log n). Auxiliary space is O(1).

## Python solution

[View the source](./search.py) · [Shared cases](../test_cases.json)

```python
def search(values: list[int], target: int) -> int:
    """Double the probe until it brackets the first possible match."""
    if not values or values[0] >= target:
        return 0 if values and values[0] == target else -1

    probe = 1
    while probe < len(values) and values[probe] < target:
        probe *= 2

    # The preceding probe was strictly below target. Keep the upper probe.
    left, right = probe // 2 + 1, min(probe + 1, len(values))
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left if left < len(values) and values[left] == target else -1
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/searching/tests.py TestSearching.test_exponential_search
```
