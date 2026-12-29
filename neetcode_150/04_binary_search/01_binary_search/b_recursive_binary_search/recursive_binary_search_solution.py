from typing import List


class RecursiveBinarySearchSolution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(left, right):
            if left > right:
                return -1
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return binary_search(left=mid + 1, right=right)
            else:
                return binary_search(left=left, right=mid - 1)
        start_left, start_right = 0, len(nums) - 1
        return binary_search(left=start_left, right=start_right)
