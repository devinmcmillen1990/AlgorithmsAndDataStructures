[Binary Search Category](../../README.md) / [Binary Search](../PROBLEM.md)

# Binary Search - Iterative Binary Search

The target, if present, must be between indices `left` and `right`, including both endpoints. Compute `mid = (left + right) // 2` and compare `nums[mid]` with the target.

- If the values match, return `mid`.
- If `nums[mid] < target`, all values through `mid` are too small. Set `left = mid + 1`.
- If `nums[mid] > target`, all values from `mid` onward are too large. Set `right = mid - 1`.

When `left > right`, there are no candidates left. Return `-1`.

## Worked Example

Search for `4` in `[-1, 0, 2, 4, 6, 8]`. The bounds below are the values at the start of each iteration.

| `left` | `right` | `mid` | `nums[mid]` | Notes |
| --- | --- | --- | --- | --- |
| 0 | 5 | 2 | 2 | The target is larger. Move `left` to 3. |
| 3 | 5 | 4 | 6 | The target is smaller. Move `right` to 3. |
| 3 | 3 | 3 | 4 | The last candidate matches. Return index 3. |

## Python Solution

```python
from typing import List


class IterativeBinarySearch:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
```

Each unsuccessful comparison removes at least half of the remaining candidates. For `n` elements, the search takes `O(log n)` time in the worst case and uses `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why use `left <= right`? | When the two indices are equal, one candidate remains. The last row of the example shows why it matters. |
| Why move past `mid`? | The comparison has already ruled out that index. For `[2, 8]` and target 8, setting `left = mid` would leave the bounds unchanged. |
| What if the target is absent? | Once the loop ends, `left` is the insertion position that would preserve sorted order. This problem asks for `-1` in that case. |
| How does recursion change the search? | The [recursive solution](../b_recursive_binary_search/SOLUTION.md) passes the smaller interval to another call, using `O(log n)` stack space. |

[Back to Binary Search](../PROBLEM.md)
