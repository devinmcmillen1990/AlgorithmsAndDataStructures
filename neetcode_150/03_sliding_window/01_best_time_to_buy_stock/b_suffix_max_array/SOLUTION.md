[Sliding Window](../../README.md) / [Best Time to Buy and Sell Stock](../PROBLEM.md)

# Best Time to Buy and Sell Stock - Suffix Maximum Array

For a fixed buy price, the best sale is at the highest price on a later day. The [brute-force solution](../a_brute_force/SOLUTION.md) searches those later days for every purchase. Precompute their maximum prices once so each possible buy takes a single lookup.

- `suffix_max[i]` is the highest price **on or after** index `i`.
- `suffix_max[i + 1]` is the highest price **strictly after** index `i`. Use this value when buying at `i`.

## Build `suffix_max` from right to left

Take `prices = [7, 1, 5, 3, 6, 4]`. The last suffix contains only the last price, so set `suffix_max[-1] = prices[-1]`. Then work backward from index `n - 2` to 0. At each step, the maximum for the entire suffix to the right is already available.

`suffix_max[i] = max(prices[i], suffix_max[i + 1])`

The rows follow execution order. Each array still reads left to right from index 0 to 5. In this example, the leading zeros mark entries that have yet to be filled.

| Index `i` | Calculation | `suffix_max` after the step | Notes |
| --- | --- | --- | --- |
| 5 | `prices[5] = 4` | `[0, 0, 0, 0, 0, 4]` | Initialize the last entry before the loop. |
| 4 | `max(6, 4) = 6` | `[0, 0, 0, 0, 6, 4]` | The price at index 4 becomes the new maximum. |
| 3 | `max(3, 6) = 6` | `[0, 0, 0, 6, 6, 4]` | Keep the higher price from index 4. |
| 2 | `max(5, 6) = 6` | `[0, 0, 6, 6, 6, 4]` | The maximum stays 6 even though the next price is 3. |
| 1 | `max(1, 6) = 6` | `[0, 6, 6, 6, 6, 4]` | Adding the price 1 leaves the maximum unchanged. |
| 0 | `max(7, 6) = 7` | `[7, 6, 6, 6, 6, 4]` | The highest price in the full array is 7. |

## Check buy days from left to right

Start `max_profit` at 0 because skipping the trade is allowed. For each buy index `i`, compute `profit = suffix_max[i + 1] - prices[i]`. The last possible buy index is `n - 2` (4 here). Index 5 can only be a sell day.

| Buy index `i` | Buy price | Best later price | `profit` | `max_profit` | Notes |
| --- | --- | --- | --- | --- | --- |
| 0 | 7 | 6 | `6 - 7 = -1` | 0 | The price 7 is available only on the buy day. Skip this loss. |
| 1 | 1 | 6 | `6 - 1 = 5` | 5 | Selling at index 4 gives a new best profit. |
| 2 | 5 | 6 | `6 - 5 = 1` | 5 | The same sale price yields less profit at this higher buy price. |
| 3 | 3 | 6 | `6 - 3 = 3` | 5 | A profit of 3 still falls short of 5. |
| 4 | 6 | 4 | `4 - 6 = -2` | 5 | Only index 5 remains as a possible sale. |

The maximum profit is **5**. Buy at index 1 for 1 and sell at index 4 for 6.

## Python Solution

```python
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
```

Both passes take `O(n)` time in total. The `suffix_max` array stores one price per day, so the solution uses `O(n)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why does the first pass run backward? | Each entry depends on `suffix_max[i + 1]`. Moving right to left ensures that entry is ready when needed. |
| Does the profit scan have to run forward? | No. Once the array is complete, you can check the buy days in either order. The table follows the code. |
| What happens with one day or falling prices? | With one day, the profit loop has no iterations. With falling prices, every trade loses money. In both cases, `max_profit` stays 0. |
| Can you use `O(1)` extra space? | Yes. Start with the last price and scan backward. Compute each profit using the best later price **before** including the current price in the running maximum. |

[Back to Best Time to Buy and Sell Stock](../PROBLEM.md)
