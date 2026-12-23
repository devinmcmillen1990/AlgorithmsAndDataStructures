[Arrays and Hashing](../../README.md) / [Contains Duplicates](../PROBLEM.md)

# Contains Duplicates - Sorting Solution

Sorting groups equal values together, so any duplicate creates at least one matching pair of neighbors. Scan adjacent pairs and return `True` on the first match.

```python
from typing import List


class SortingSolution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                return True
        return False
```

Sorting takes `O(n log n)` time in the worst case. The adjacent-pair scan takes `O(n)` time, so the overall worst-case time is `O(n log n)`.

`nums.sort()` reorders the caller's list in place. In CPython, the sort can use `O(n)` temporary space. The scan itself uses `O(1)` extra space.

[Back to Contains Duplicates](../PROBLEM.md)
