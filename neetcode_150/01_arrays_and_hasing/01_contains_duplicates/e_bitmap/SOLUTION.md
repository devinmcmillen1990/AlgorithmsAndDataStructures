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

[Back to Contains Duplicates](../PROBLEM.md)
