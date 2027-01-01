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
