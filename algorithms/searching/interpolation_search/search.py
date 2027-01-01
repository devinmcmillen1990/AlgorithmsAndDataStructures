def search(values: list[int], target: int) -> int:
    """Estimate a position using the endpoint values of a sorted list."""
    left, right = 0, len(values) - 1
    while left <= right and values[left] <= target <= values[right]:
        if values[left] == target:
            return left
        # Now values[left] < target <= values[right], so the divisor is positive.
        span = values[right] - values[left]
        probe = left + (target - values[left]) * (right - left) // span
        if values[probe] < target:
            left = probe + 1
        elif values[probe] > target:
            right = probe - 1
        elif values[probe - 1] < target:
            return probe
        else:
            right = probe - 1
    return -1
