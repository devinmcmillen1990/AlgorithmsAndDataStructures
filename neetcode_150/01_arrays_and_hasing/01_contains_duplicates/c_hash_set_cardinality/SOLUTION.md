[Arrays and Hashing](../../README.md) / [Contains Duplicates](../PROBLEM.md)

# Contains Duplicates - Hash Set Cardinality Solution

The cardinality of `set(nums)` is the number of distinct values in `nums`. If any value repeats, the set is smaller than the array. For example, `[1, 2, 3, 3]` has four entries but only three distinct values.

```python
from typing import List


class HashSetCardinalitySolution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) != len(nums)
```

Building the set takes `O(n)` time on average and uses up to `O(n)` extra space. This approach processes the entire array even when the first two values match.

[Back to Contains Duplicates](../PROBLEM.md)
