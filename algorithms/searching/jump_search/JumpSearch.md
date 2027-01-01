[Back to Searching](../README.md)

# Jump Search

## Problem

Given a nondecreasing list of integers and a target, return its first index or −1 if it is absent. For [1, 3, 5, 5, 5, 9, 12, 15] and target 5, return 2.

## Solution

Probe the last item of each block. Skip a block only when that item is strictly smaller than the target. Scan the first candidate block from its start, including the final partial block.

```text
With width 2, check block ends 1 and 3. Scan from index 2.
```

For width w there are at most about n/w probes and w local checks. Choosing w near √n balances those costs.

**Complexity.** Worst-case time is O(√n). Auxiliary space is O(1).

## Python solution

[View the source](./search.py) · [Shared cases](../test_cases.json)

```python
from math import isqrt


def search(values: list[int], target: int) -> int:
    """Skip blocks whose last element is too small, then scan one block."""
    n = len(values)
    width = max(1, isqrt(n))
    for start in range(0, n, width):
        end = min(start + width, n)
        if values[end - 1] < target:
            continue
        for i in range(start, end):
            if values[i] >= target:
                return i if values[i] == target else -1
        break
    return -1
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/searching/tests.py TestSearching.test_jump_search
```
