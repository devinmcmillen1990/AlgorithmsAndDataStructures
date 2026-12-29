[Sliding Window](../../README.md) / [Best Time to Buy and Sell Stock](../PROBLEM.md)

# Best Time to Buy and Sell Stock - Two Pointers

At the start of each iteration, `prices[left]` is the lowest price seen before `right`. Treat `right` as a possible sale day. If its price is higher, compare the profit with the best seen so far. If its price is equal or lower, move `left` to `right`. This new purchase would do at least as well for every future sale.

## Worked Example

For `prices = [7, 1, 5, 3, 6, 4]`, start with `left = 0` and `right = 1`.

| `right` | Price | `left` after the step | `max_profit` | Notes |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 0 | Move the buy day to index 1 because 1 is cheaper than 7. |
| 2 | 5 | 1 | 4 | Selling at 5 gives `5 - 1 = 4`. |
| 3 | 3 | 1 | 4 | The price fell from 5 to 3, but 1 is still the cheapest buy. |
| 4 | 6 | 1 | 5 | Selling at 6 improves the profit to `6 - 1 = 5`. |
| 5 | 4 | 1 | 5 | Selling at 4 earns only 3, so keep the earlier result. |

## Python Solution

```python
from typing import List


class TwoPointerSolution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1
        max_profit = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                max_profit = max(profit, max_profit)
            else:
                left = right
            right += 1
        return max_profit
```

The right pointer advances once per iteration. For `n` prices, the scan takes `O(n)` time and uses `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why keep just one buy day? | For any given sale, the cheapest earlier purchase earns the most. [Brute force](../a_brute_force/SOLUTION.md) checks every earlier purchase, including more expensive ones. |
| What if the prices at both pointers are equal? | Moving `left` to the later day keeps the same purchase price. The next iteration still checks a strictly later sale. |
| Does a drop from yesterday always move `left`? | No. The comparison is against the best buy price. A drop from 5 to 3 leaves a buy price of 1 unchanged. |
| Do we need the buy index if we only return the profit? | No. The [greedy running minimum](../d_greedy_running_minimum/SOLUTION.md) stores just the lowest price and best profit. |

[Back to Best Time to Buy and Sell Stock](../PROBLEM.md)
