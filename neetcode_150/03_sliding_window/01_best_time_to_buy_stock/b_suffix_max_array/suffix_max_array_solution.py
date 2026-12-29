from typing import List


class SuffixMaxArraySolution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        n = len(prices)
        suffix_max = [0] * n
        suffix_max[-1] = prices[-1]
        for i in range(n - 2, -1, -1):
            suffix_max[i] = max(prices[i], suffix_max[i + 1])
        max_profit = 0
        for i in range(n - 1):
            profit = suffix_max[i + 1] - prices[i]
            max_profit = max(max_profit, profit)
        return max_profit
