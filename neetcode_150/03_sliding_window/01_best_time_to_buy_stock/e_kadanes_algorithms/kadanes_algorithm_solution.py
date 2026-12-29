from typing import List


class KadanesAlgorithmSolution:
    def maxProfit(self, prices: List[int]) -> int:
        current_profit = 0
        max_profit = 0
        for i in range(1, len(prices)):
            difference = prices[i] - prices[i - 1]
            current_profit = max(0, current_profit + difference)
            max_profit = max(max_profit, current_profit)
        return max_profit
