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

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why use a set instead of a dictionary? | We only need to know whether a value has appeared. A dictionary is useful if we also need its count or first index. |
| Why is hash set lookup only expected `O(1)`? | A lookup usually checks very few slots. Hash collisions can force it to examine every stored value, taking `O(n)` time. |
| Can you improve upon `O(n)` time? | A repeat can end the scan early. In the worst case, every value is distinct, and any unread element could hide a duplicate. |
| What if the input is a continuous stream? | Keep `seen` between arrivals. Check each value before adding it so you can report a repeat immediately. The [cardinality solution](../c_hash_set_cardinality/SOLUTION.md) needs the full input. |
| What if the stream exceeds available memory? | If `seen` outgrows memory, use a disk-backed set. For finite input, you can also partition by hash and check each partition separately. A Bloom filter is an option if false positives are acceptable. |
| What if the integers have a small, bounded range? | A [bitmap](../e_bitmap/SOLUTION.md) uses one bit per possible value and avoids hash collisions. |
| What if the array is already sorted? | [Compare adjacent values](../d_sorting/SOLUTION.md). Keeping just the previous value reduces extra space to `O(1)`. |
| Can you solve this with `O(1)` additional memory? | [Brute force](../a_brute_force/SOLUTION.md) preserves the array. If reordering is allowed, use iterative in-place heapsort followed by the [adjacent scan](../d_sorting/SOLUTION.md). |

[Back to Contains Duplicates](../PROBLEM.md)
