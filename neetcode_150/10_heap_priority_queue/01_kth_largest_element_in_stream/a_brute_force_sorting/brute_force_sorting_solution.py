from typing import List


class BruteForceSortingSolution:
    def __init__(self, k: int, nums: List[int]) -> None:
        self.k = k
        self.nums = nums.copy()

    def add(self, val: int) -> int:
        self.nums.append(val)
        return sorted(self.nums)[-self.k]
