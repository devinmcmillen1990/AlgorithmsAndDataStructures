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
