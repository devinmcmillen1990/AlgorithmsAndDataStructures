def search(values: list[int], target: int) -> int:
    """Double the probe until it brackets the first possible match."""
    if not values or values[0] >= target:
        return 0 if values and values[0] == target else -1

    probe = 1
    while probe < len(values) and values[probe] < target:
        probe *= 2

    # The preceding probe was strictly below target. Keep the upper probe.
    left, right = probe // 2 + 1, min(probe + 1, len(values))
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left if left < len(values) and values[left] == target else -1
