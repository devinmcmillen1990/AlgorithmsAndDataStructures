[Arrays and Hashing](../../README.md) / [Contains Duplicates](../PROBLEM.md)

# Contains Duplicates - Hash Set Solution

Before each iteration, `seen` contains every distinct value from earlier in the array. If the current value is already in `seen`, return `True` immediately. Otherwise, add it and continue. Reaching the end means every value was distinct.

```python
from typing import List


class HashSetSolution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
```

Set lookups and insertions take constant time on average, so the scan takes `O(n)` time on average. The set uses up to `O(n)` extra space.

[Back to Contains Duplicates](../PROBLEM.md)
