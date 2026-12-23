# Contains Duplicates - Brute Force Solution

Compare each value with every value that follows it. Starting the inner loop at `i + 1` checks each pair of positions once and avoids comparing a value with itself. Return `True` on the first match.

```python
from typing import List


class BruteForceSolution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False
```

The worst case takes `O(n^2)` time and `O(1)` extra space. If all values are distinct, the loops make `n(n - 1) / 2` comparisons.

At the maximum input length of 100,000, that means nearly five billion comparisons.
