[Back to Sliding Window](../README.md)

# Best Time to Buy and Sell Stock

[View this problem on NeetCode](https://neetcode.io/problems/buy-and-sell-crypto/question?list=neetcode150)

**Topics** Array, Dynamic Programming

Each entry `prices[i]` gives the price of one NeetCoin on day `i`. You can buy once and sell once on a later day.

Return the largest profit `prices[sell] - prices[buy]` with `buy < sell`. You can skip the trade, so return `0` if there is only one day or no profitable sale.

## Examples

```text
Input: prices = [10, 1, 5, 6, 7, 1]
Output: 6
Explanation: Buy at index 1 for 1 and sell at index 4 for 7. The profit is 7 - 1 = 6.

Input: prices = [10, 8, 7, 5, 2]
Output: 0
Explanation: Every later price is lower, so the best choice is to skip the trade.
```

## Constraints

- `1 <= prices.length <= 100,000`
- `0 <= prices[i] <= 10,000`

## Solutions

- [Brute Force](./a_brute_force/SOLUTION.md)
- [Suffix Maximum Array](./b_suffix_max_array/SOLUTION.md)
- [Two Pointers](./c_two_pointers/SOLUTION.md)
- [Greedy Running Minimum](./d_greedy_running_minimum/SOLUTION.md)
- [Kadane's Algorithm](./e_kadanes_algorithms/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test every solution against [`test_cases.json`](./test_cases.json).

```shell
python 03_sliding_window/01_best_time_to_buy_stock/tests.py
```
