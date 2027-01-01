def search(values: list[int], target: int) -> int:
    """Find the first target in a nondecreasing list."""
    left, right = 0, len(values)
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            # Equality may still have an earlier match.
            right = mid
    return left if left < len(values) and values[left] == target else -1
