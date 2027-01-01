[Back to Searching](../README.md)

# Linear Search

## Problem

Given a nondecreasing list of integers and a target, return its first index or −1 if it is absent. For [1, 3, 5, 5, 5, 9, 12, 15] and target 5, return 2.

## Solution

Check values from left to right. The first success has no earlier match because every earlier index has been visited. This also works on unsorted data.

```text
Inspect 1, then 3, then 5 at index 2.
```

On unsorted data every unread position could contain the target. A failed search requires a full scan.

**Complexity.** Worst-case time is O(n). Auxiliary space is O(1).

## Python solution

[View the source](./search.py) · [Shared cases](../test_cases.json)

```python
def search(values: list[int], target: int) -> int:
    """Return the first matching position, even on unsorted input."""
    for i, value in enumerate(values):
        if value == target:
            return i
    return -1
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/searching/tests.py TestSearching.test_linear_search
```
