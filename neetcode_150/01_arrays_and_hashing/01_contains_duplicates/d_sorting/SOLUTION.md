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

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Can you solve this with `O(1)` additional memory? | Yes. Replace `nums.sort()` with in-place heapsort using iterative sift-down, then scan adjacent pairs. This takes `O(n log n)` time. [Brute force](../a_brute_force/SOLUTION.md) also uses constant space and preserves the original order. |
| What if the array is already sorted? | Skip `nums.sort()` and run the adjacent-pair loop. It takes `O(n)` time and `O(1)` extra space. |
| Can you improve upon `O(n)` time for sorted input? | No. Change any one value in `[1, 2, 3, 4]` to match a neighbor. The array stays sorted, and an algorithm that skips that position would miss the duplicate. |
| What if the input is a continuous stream? | For a sorted stream, keep only the previous value. For an unordered stream, use a [hash set](../b_hash_set/SOLUTION.md) to remember earlier values. |
| What if the integers have a small, bounded range? | A [bitmap](../e_bitmap/SOLUTION.md) checks for repeats in `O(n + R)` time, where `R` is the range size, and leaves the input order intact. |

[Back to Contains Duplicates](../PROBLEM.md)
