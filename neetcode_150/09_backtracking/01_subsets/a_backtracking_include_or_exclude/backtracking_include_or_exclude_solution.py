from typing import List


class BacktrackingIncludeOrExcludeSolution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def dfs(i: int) -> None:
            if i == len(nums):
                result.append(path.copy())
                return

            path.append(nums[i])
            dfs(i + 1)  # Include nums[i].
            path.pop()
            dfs(i + 1)  # Exclude nums[i].

        dfs(0)
        return result
