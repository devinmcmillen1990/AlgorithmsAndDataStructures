from typing import List


class BacktrackingWithForLoopSolution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def dfs(start: int) -> None:
            result.append(path.copy())
            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(i + 1)
                path.pop()  # Restore the path before trying the next choice.

        dfs(0)
        return result
