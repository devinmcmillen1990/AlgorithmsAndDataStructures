[Arrays and Hashing](../../README.md) / [Contains Duplicates](../PROBLEM.md)

# Contains Duplicates - Brute Force Solution

Compare each value with every value that follows it. 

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

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Can you solve this with `O(1)` additional memory? | Yes. The two loop indices take constant space, and the input stays unchanged. |
| What if the array is already sorted? | Equal values occur together. [Compare adjacent elements](../d_sorting/SOLUTION.md) in one pass instead of checking every pair. |
| What if the integers have a small, bounded range? | Use a [bitmap](../e_bitmap/SOLUTION.md) to replace the inner loop with a single bit check for each value. |
| Can you improve upon `O(n)` time? | A [hash set](../b_hash_set/SOLUTION.md) brings the quadratic scan down to expected `O(n)` time. No exact solution can beat linear time in the worst case. |

[Back to Contains Duplicates](../PROBLEM.md)
