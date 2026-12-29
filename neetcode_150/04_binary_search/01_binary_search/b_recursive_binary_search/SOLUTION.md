[Binary Search Category](../../README.md) / [Binary Search](../PROBLEM.md)

# Binary Search - Recursive Binary Search

Each call searches the inclusive interval from `left` to `right` in the original array. If `left > right`, the interval is empty, so return `-1`. If the middle value matches the target, return its index.

Otherwise, the sorted order leaves just one side to search. A middle value below the target requires a call on `[mid + 1, right]`. A middle value above the target requires a call on `[left, mid - 1]`. Each call returns the result of the smaller search to its caller.

## Worked Example

Search for `3` in `[-1, 0, 2, 4, 6, 8]`. The target lies between 2 and 4, so the calls eventually reach an empty interval.

| `left` | `right` | `mid` | `nums[mid]` | Notes |
| --- | --- | --- | --- | --- |
| 0 | 5 | 2 | 2 | Search indices 3 through 5. |
| 3 | 5 | 4 | 6 | Search index 3 alone. |
| 3 | 3 | 3 | 4 | The target is smaller, so call `binary_search(3, 2)`. |
| 3 | 2 | — | — | The bounds crossed. Return `-1` through every pending call. |

## Python Solution

```python
from typing import List


class RecursiveBinarySearchSolution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(left, right):
            if left > right:
                return -1
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return binary_search(left=mid + 1, right=right)
            else:
                return binary_search(left=left, right=mid - 1)
        start_left, start_right = 0, len(nums) - 1
        return binary_search(left=start_left, right=start_right)
```

Each call does constant work and searches at most half of the remaining elements. The worst-case time is `O(log n)`. Each pending call keeps its own local variables, so the call stack uses `O(log n)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why check `left > right` before computing the midpoint? | An empty interval has no valid middle element. The base case stops the search before it reads an excluded index. |
| Why pass indices instead of array slices? | Python list slices copy elements. Passing bounds avoids those copies and preserves the original indices. |
| Why return the recursive call's result? | The outer call needs the index or `-1` found by the inner call. Without `return`, it would fall through and produce `None`. |
| Can binary search use constant extra space? | Yes. The [iterative solution](../a_iterative_binary_search/SOLUTION.md) updates the bounds in a loop and uses `O(1)` extra space. |

[Back to Binary Search](../PROBLEM.md)
