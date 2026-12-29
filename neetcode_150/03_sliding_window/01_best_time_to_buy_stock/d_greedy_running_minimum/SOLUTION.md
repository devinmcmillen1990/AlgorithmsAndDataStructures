[Sliding Window](../../README.md) / [Best Time to Buy and Sell Stock](../PROBLEM.md)

# Best Time to Buy and Sell Stock - Greedy Running Minimum

For each possible sale day, the largest profit comes from the cheapest earlier purchase. The [two-pointer solution](../c_two_pointers/SOLUTION.md) keeps the index of that purchase. Here we only need its price, `min_price`.

Update `min_price` with today's price, then compare `price - min_price` with `max_profit`. If today sets a new low, the difference is zero. That represents skipping a trade today. A positive difference always uses a strictly earlier purchase.

For example, in `[2, 9, 5, 0, 3]`, selling at 9 after buying at 2 earns 7. The later price of 0 changes `min_price`, but the best profit stays 7 because the only remaining sale would earn 3.

## Python Solution

```python
from typing import List


class GreedyRunningMinimumSolution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_profit = 0
        for price in prices:
            min_price = min(price, min_price)
            max_profit = max(max_profit, price - min_price)
        return max_profit
```

Each price takes constant work. The scan takes `O(n)` time for `n` prices and uses `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why initialize `min_price` to infinity? | The first price automatically becomes the minimum, even if it is the largest allowed price. |
| Why is it safe to forget a higher buy price? | A cheaper purchase gives at least as much profit on every future sale. The algorithm has already recorded the best earlier sale. |
| Can this process prices as they arrive? | Yes. Keep the running minimum and the best profit, then update both for each new price. |
| How does this relate to adding daily price changes? | After each day, `price - min_price` equals `current_profit` in [Kadane's algorithm](../e_kadanes_algorithms/SOLUTION.md). Both reset the candidate profit to zero at a new low. |

[Back to Best Time to Buy and Sell Stock](../PROBLEM.md)
