[Arrays and Hashing](../../README.md) / [Contains Duplicates](../PROBLEM.md)

# Contains Duplicates - Bitmap Solution

Reserve one bit for each integer from `low = min(nums)` through `high = max(nums)`. Subtracting `low` maps the smallest value to bit zero, even when the input contains negative numbers.

Each byte holds eight bits. For a given `index`, `index >> 3` selects the byte and `index & 7` gives the bit position within it. If the selected bit is already set, the value has appeared before. Otherwise, set the bit and continue.

For example, in `[8, 0, 8]`, both values use bit position zero. The first `8` sets that bit in byte 1, and `0` sets it in byte 0. Only the second `8` finds its bit already set.

```python
from typing import List


class BitmapSolution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False
        low = min(nums)
        high = max(nums)
        bitmap = bytearray((high - low + 8) // 8)
        for num in nums:
            index = num - low
            byte = index >> 3
            mask = 1 << (index & 7)

            if bitmap[byte] & mask:
                return True
            bitmap[byte] |= mask
        return False
```

For a nonempty array of length `n`, let `R = high - low + 1` be the number of integers in the inclusive range. Rounding up to whole bytes gives `(R + 7) // 8`, which equals `(high - low + 8) // 8`.

Finding the bounds and scanning the array take `O(n)` time. Including bitmap initialization, the total time is `O(n + R)` and the extra space is `O(R)` bits.

This approach works best when values are close together. Even the two-element input `[-1000000000, 1000000000]` requires 250,000,001 bytes (about 238 MiB) for the bitmap.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| What if the integers have a small, bounded range? | Allocate the bitmap from the known bounds and skip `min` and `max`. For example, values from 0 through 255 need just 256 bits, or 32 bytes. A boolean array also works. |
| Can you solve this with `O(1)` additional memory? | A fixed range gives a fixed-size bitmap. If the range can grow, the bitmap needs `O(R)` bits. [Brute force](../a_brute_force/SOLUTION.md) uses constant space regardless of the range. |
| What if the array is already sorted? | [Compare adjacent values](../d_sorting/SOLUTION.md) to avoid allocating a bitmap or finding the bounds. |
| What if the input is a continuous stream? | With known bounds, allocate the bitmap once and check each arrival. If the bounds are unknown, a [hash set](../b_hash_set/SOLUTION.md) can grow as new values appear. |
| What if the stream exceeds available memory? | Stream length alone does not matter if the bitmap fits. If the range is too wide, a disk-backed set gives exact answers. A Bloom filter can flag a new value as a repeat. |

[Back to Contains Duplicates](../PROBLEM.md)
