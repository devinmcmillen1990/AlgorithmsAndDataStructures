def search(values: list[int], target: int) -> int:
    """Narrow a sorted interval with two probes per round."""
    left, right = 0, len(values)
    while left < right:
        third = (right - left) // 3
        first, second = left + third, right - 1 - third
        # Treat equality as an upper bound so equal runs crossing a probe survive.
        if values[first] >= target:
            right = first
        elif values[second] < target:
            left = second + 1
        else:
            left, right = first + 1, second
    return left if left < len(values) and values[left] == target else -1
