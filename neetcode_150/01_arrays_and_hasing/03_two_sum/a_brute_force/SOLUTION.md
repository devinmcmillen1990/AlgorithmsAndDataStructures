[Arrays and Hashing](../../README.md) / [Two Sum](../PROBLEM.md)

# Two Sum - Brute Force Solution

For each index `i`, try every index `j` to its right. Starting at `i + 1` visits each pair of distinct positions once and guarantees the smaller index comes first. Return the pair as soon as its sum equals `target`.

```python
from typing import List


class BruteForceSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []
```

For `n` numbers, the loops check up to `n(n - 1) / 2` pairs. The worst case takes `O(n^2)` time and `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Can two equal numbers form the answer? | Yes. In `[5, 5]`, the values at indices 0 and 1 add up to 10. Each index is used once. |
| Can you improve the running time if the input is already sorted? | Yes. [Scan from both ends](../b_sorting_and_two_pointers/SOLUTION.md) in `O(n)` time with `O(1)` extra space. |
| What if the input is unsorted and extra memory is available? | A [one-pass hash map](../d_one_pass_hash_map/SOLUTION.md) finds the pair in `O(n)` time on average using up to `O(n)` extra space. |
| What if you need every matching index pair? | Append each match to a list and finish both loops. The list can contain up to `n(n - 1) / 2` pairs when every value is zero and the target is zero. |

[Back to Two Sum](../PROBLEM.md)
