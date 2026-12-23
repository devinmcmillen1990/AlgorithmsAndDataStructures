from typing import List


class TwoPassHashMapSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {num: i for i, num in enumerate(nums)}
        for i, num in enumerate(nums):
            j = indices.get(target - num)
            if j is not None and i < j:
                return [i, j]
        return []
