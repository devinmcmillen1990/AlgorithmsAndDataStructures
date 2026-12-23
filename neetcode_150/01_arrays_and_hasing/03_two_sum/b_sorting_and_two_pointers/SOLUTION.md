[Arrays and Hashing](../../README.md) / [Two Sum](../PROBLEM.md)

# Two Sum - Sorting and Two Pointers Solution

Sort pairs of `(value, original_index)` by value. Start with the smallest and largest values and move the pointers toward each other.

- If the sum is too small, every other partner for the left value gives an equal or smaller sum. Move `left` forward.
- If the sum is too large, every other partner for the right value gives an equal or larger sum. Move `right` back.

```python
from typing import List


class SortingAndTwoPointersSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexed = sorted((num, i) for i, num in enumerate(nums))
        left, right = 0, len(indexed) - 1
        while left < right:
            total = indexed[left][0] + indexed[right][0]
            if total == target:
                return sorted([indexed[left][1], indexed[right][1]])
            if total < target:
                left += 1
            else:
                right -= 1
        return []
```

Sorting `n` pairs takes `O(n log n)` time in the worst case. The scan takes `O(n)` time because each pointer moves in only one direction. Overall, the solution takes `O(n log n)` time and `O(n)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why sort the two indices before returning them? | Value order can reverse index order. For `[9, 2]` and target 11, the sorted pairs are `(2, 1)` and `(9, 0)`. The required answer is `[0, 1]`. |
| Why stop when the pointers meet? | A single position cannot supply both numbers. Keeping `left < right` still allows equal values at different positions. |
| What if the array is already sorted? | Use the pointers directly on `nums` and return `[left, right]`. This takes `O(n)` time and `O(1)` extra space. |
| What are the trade-offs for unsorted input? | [Brute force](../a_brute_force/SOLUTION.md) uses constant extra space. A [two-pass hash map](../c_two_pass_hash_map/SOLUTION.md) avoids sorting and takes linear time on average. |

[Back to Two Sum](../PROBLEM.md)
