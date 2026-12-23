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

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why use a set instead of a dictionary? | `len(set(nums))` gives the number of distinct values directly. Storing a count for each value adds no useful information here. |
| Why is hash set lookup only expected `O(1)`? | With well-distributed hashes, each membership check during set construction examines a constant number of slots on average. Many collisions can make a single check take `O(n)` time. |
| Can you improve upon `O(n)` time? | Constructing `set(nums)` always reads the entire array. The [incremental hash set](../b_hash_set/SOLUTION.md) can stop at the first repeat, but exact detection still takes a full scan in the worst case. |
| What if the input is a continuous stream? | An endless stream has no final length to compare. [Check membership as each value arrives](../b_hash_set/SOLUTION.md) to report the first repeat. |

[Back to Contains Duplicates](../PROBLEM.md)
