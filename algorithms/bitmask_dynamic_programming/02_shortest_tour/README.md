[Back to Bitmask Dynamic Programming](../README.md)

# Shortest Round Trip

## Problem

For 1 to 15 cities, a square matrix gives directed travel costs with zero diagonal. Start at city 0, visit every other city once and return to 0. Find the minimum total cost.

## Examples

```text
tour([[0, 1, 9], [7, 0, 3], [2, 5, 0]])  →  6
tour([[0]])  →  0
```

## Solution

Keep both the visited set and the last city. The cost to add the next city depends on the endpoint. Among paths reaching the same state, keep just the cheapest. Only add the edge back to 0 after visiting all cities.

### First example, step by step

```text
path             cost before return     closing edge     total
0 → 1 → 2             1 + 3 = 4              2             6
0 → 2 → 1             9 + 5 = 14             7            21

The visited mask is 111 for both paths, but their endpoints differ.
```

**Complexity.** Held–Karp uses O(n² · 2ⁿ) time and O(n · 2ⁿ) space.

## Python solution

[View the source](./shortest_tour.py) · [Shared implementation](../bitmask_dynamic_programming.py)

```python
from algorithms.bitmask_dynamic_programming.bitmask_dynamic_programming import members


def tour(cost: list[list[int]]) -> int:
    n = len(cost)
    if n == 0 or any(len(row) != n for row in cost):
        raise ValueError("Expected a nonempty square cost matrix")
    full = (1 << n) - 1
    dp: list[dict[int, int]] = [{} for _ in range(full + 1)]
    dp[1][0] = 0
    # Only odd masks contain the starting city, whose bit is 1.
    for mask in range(1, full, 2):
        for nxt in members(full ^ mask):
            dest = dp[mask | (1 << nxt)]
            for last, price in dp[mask].items():
                candidate = price + cost[last][nxt]
                if nxt not in dest or candidate < dest[nxt]:
                    dest[nxt] = candidate
    return min(price + cost[last][0] for last, price in dp[full].items())
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/bitmask_dynamic_programming/tests.py TestBitmaskDynamicProgramming.test_shortest_tour
```
