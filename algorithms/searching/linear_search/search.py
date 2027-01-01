def search(values: list[int], target: int) -> int:
    """Return the first matching position, even on unsorted input."""
    for i, value in enumerate(values):
        if value == target:
            return i
    return -1
