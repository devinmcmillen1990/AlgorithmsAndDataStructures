[Sliding Window](../../README.md) / [Best Time to Buy and Sell Stock](../PROBLEM.md)

# Best Time to Buy and Sell Stock - Kadane's Algorithm

The profit from one trade is the sum of the daily price changes while you hold the stock. For prices `[1, 5, 3, 6]`, the intermediate prices cancel out when you add the changes together. You get `(5 - 1) + (3 - 5) + (6 - 3) = 6 - 1 = 5`. Finding the best trade therefore means finding the **consecutive stretch of daily changes with the largest sum**. Kadane's algorithm does this in one pass.

At each index `i`, `current_profit` tracks the best profit you could earn by selling today, or 0 if you skip the trade. Add today's price change to yesterday's `current_profit`. If the result is negative, reset it to 0 because buying at today's lower price would be better for any future sale. Meanwhile, `max_profit` remembers the best profit seen on any day.

## Worked Example

For `prices = [7, 1, 5, 3, 6, 4]`, both profit variables start at 0. The loop starts at index 1 because calculating a price change requires two days.

| Index `i` | `difference` | `current_profit` | `max_profit` | Notes |
| --- | --- | --- | --- | --- |
| 1 | `1 - 7 = -6` | 0 | 0 | Reset to 0. The price of 1 gives us a cheaper starting point. |
| 2 | `5 - 1 = +4` | 4 | 4 | Buying at 1 and selling at 5 would earn 4. |
| 3 | `3 - 5 = -2` | 2 | 4 | The price fell, but the trade is still profitable. Keep the remaining gain of 2. |
| 4 | `6 - 3 = +3` | 5 | 5 | The gain of 3 brings the running profit to `2 + 3 = 5`. |
| 5 | `4 - 6 = -2` | 3 | 5 | Selling today would earn 3. The earlier sale at 6 still wins. |

The best trade is to buy at index 1 and sell at index 4. The changes from that trade sum to `4 - 2 + 3 = 5`, so the function returns **5**.

## Python Solution

```python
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
```

The loop computes each daily change once, so it takes `O(n)` time. Computing the changes as needed keeps extra space at `O(1)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why keep a negative daily change? | A dip can be part of the best trade. At index 3, resetting would discard the gain of 2 that carries into the next day. |
| Why not add just the positive changes? | Earning `4 + 3 = 7` would require selling at 5 and buying again at 3. The problem allows only one trade. |
| Why return `max_profit`? | At the end, `current_profit` is the best gain from selling on the final day or skipping the trade. The best sale may have happened earlier, as it did at index 4. |
| When does `current_profit` equal zero? | Today's price is the lowest seen so far, possibly tied with an earlier day. The [greedy running minimum](../d_greedy_running_minimum/SOLUTION.md) tracks that price directly. |
| What if prices only fall or there is just one day? | No trade earns a positive profit, so `max_profit` stays at 0. |

[Back to Best Time to Buy and Sell Stock](../PROBLEM.md)
