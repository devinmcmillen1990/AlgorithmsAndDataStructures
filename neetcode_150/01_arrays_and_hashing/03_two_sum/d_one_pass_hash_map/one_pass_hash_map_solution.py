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
