[Arrays and Hashing](../../README.md) / [Two Sum](../PROBLEM.md)

# Two Sum - One-Pass Hash Map Solution

Before processing index `j`, the dictionary maps each earlier value to its most recent index. Look up `target - num`. If the lookup returns an index `i`, then `i < j` and the pair sums to the target. Otherwise, record `j` as the index of `num`.

For `[5, 5]` and target 10, the first 5 has no match yet. Store its index, 0. The second 5 finds that index and returns `[0, 1]`.

```python
from typing import List


class OnePassHashMapSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}
        for j, num in enumerate(nums):
            i = indices.get(target - num)
            if i is not None:
                return [i, j]
            indices[num] = j
        return []
```

For `n` numbers, dictionary lookups and insertions take constant time on average. The scan takes `O(n)` time on average and uses up to `O(n)` extra space. It can stop as early as the second element.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why look up the complement before inserting the current value? | Inserting first could pair a value with itself when it equals half the target. Looking up first guarantees the match came from an earlier index. |
| Why check `i is not None` instead of `if i`? | Index 0 is valid, but Python treats it as false in a condition. A missing key returns `None`. |
| Can this work on a stream? | Yes. Keep the dictionary and the next index between arrivals. The [two-pass approach](../c_two_pass_hash_map/SOLUTION.md) would need to revisit the input. |
| What if extra space must be constant and the array must stay unchanged? | [Brute force](../a_brute_force/SOLUTION.md) checks each pair using `O(1)` extra space and takes `O(n^2)` time in the worst case. |

[Back to Two Sum](../PROBLEM.md)
