[Sliding Window](../../README.md) / [Best Time to Buy and Sell Stock](../PROBLEM.md)

# Best Time to Buy and Sell Stock - Brute Force

Choose each day in turn as the buy day. For that purchase, try selling on every later day and keep the largest profit. Starting `max_profit` at 0 covers the option of skipping the trade.

For `[7, 1, 5, 3, 6, 4]`, buying at 7 always loses money. Buying at 1 gives possible profits of 4, 2, 5, and 3. No later purchase improves on 5, so the best trade is to buy at index 1 and sell at index 4.

## Python Solution

```python
from typing import List


class BruteForceSolution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for buy in range(len(prices)):
            for sell in range(buy + 1, len(prices)):
                profit = prices[sell] - prices[buy]
                max_profit = max(max_profit, profit)
        return max_profit
```

For `n` days, the loops check `n(n - 1) / 2` pairs. The solution takes `O(n^2)` time and `O(1)` extra space. At 100,000 days, that is nearly five billion comparisons.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why start the inner loop at `buy + 1`? | The sale must happen after the purchase. On the last day there are no later days to try. |
| Why not subtract the lowest price from the highest? | In `[10, 2, 6]`, the price of 10 occurs before the price of 2. The best legal profit is `6 - 2 = 4`. |
| Can we avoid checking every future sale for each purchase? | Yes. A [suffix maximum array](../b_suffix_max_array/SOLUTION.md) gives the best later price in one lookup per buy day. |
| Can we do this in one pass with constant extra space? | Yes. [Two pointers](../c_two_pointers/SOLUTION.md) track a low buy price and scan later days for a sale. |

[Back to Best Time to Buy and Sell Stock](../PROBLEM.md)
