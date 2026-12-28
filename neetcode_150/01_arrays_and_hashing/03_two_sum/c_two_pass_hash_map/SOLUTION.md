[Arrays and Hashing](../../README.md) / [Two Sum](../PROBLEM.md)

# Two Sum - Two-Pass Hash Map Solution

The first pass maps each value to its last index. In the second pass, the missing value for `nums[i]` is its complement, `target - nums[i]`. Look up that complement and return `[i, j]` only when `j` is to the right of `i`.

For `[4, 5, 6]` and target 10, the first lookup finds 6 at index 2, giving `[0, 2]`.

```python
from typing import List


class TwoPassHashMapSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {num: i for i, num in enumerate(nums)}
        for i, num in enumerate(nums):
            j = indices.get(target - num)
            if j is not None and i < j:
                return [i, j]
        return []
```

For `n` numbers, the two passes take `O(n)` time on average. The dictionary stores one index per distinct value and uses up to `O(n)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why require `i < j`? | This prevents reusing one position and keeps the answer in ascending index order. In `[3, 2, 4]` with target 6, the 3 at index 0 must skip its own entry. |
| Does overwriting an earlier index lose a valid pair? | If a matching value occurs to the right of `i`, its last occurrence is also to the right. For `[5, 5]` and target 10, the dictionary stores index 1, which pairs with index 0. |
| Can you return as soon as the second number appears? | Yes. The [one-pass hash map](../d_one_pass_hash_map/SOLUTION.md) checks for a match while building the dictionary. |
| What if you need a predictable worst-case time bound without hashing? | [Sorting and two pointers](../b_sorting_and_two_pointers/SOLUTION.md) takes `O(n log n)` time in the worst case and preserves the original indices. |

[Back to Two Sum](../PROBLEM.md)
