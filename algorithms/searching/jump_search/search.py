from math import isqrt


def search(values: list[int], target: int) -> int:
    """Skip blocks whose last element is too small, then scan one block."""
    n = len(values)
    width = max(1, isqrt(n))
    for start in range(0, n, width):
        end = min(start + width, n)
        if values[end - 1] < target:
            continue
        for i in range(start, end):
            if values[i] >= target:
                return i if values[i] == target else -1
        break
    return -1
