from algorithms.bitmask_dynamic_programming.bitmask_dynamic_programming import members


def assignments(allowed: list[list[int]]) -> int:
    n = len(allowed)
    if any(len(row) != n for row in allowed):
        raise ValueError("Expected a square matrix")
    options = [sum(1 << j for j, ok in enumerate(row) if ok) for row in allowed]
    dp = [0] * (1 << n)
    dp[0] = 1
    for mask in range(len(dp) - 1):
        if dp[mask]:
            person = mask.bit_count()
            for project in members(options[person] & ~mask):
                dp[mask | (1 << project)] += dp[mask]
    return dp[-1]
