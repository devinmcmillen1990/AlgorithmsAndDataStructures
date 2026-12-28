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
