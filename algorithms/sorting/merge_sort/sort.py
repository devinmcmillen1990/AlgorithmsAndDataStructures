def sort(values: list[int]) -> list[int]:
    """Merge sorted runs of widths 1, 2, 4, ... using one shared buffer."""
    n = len(values)
    source, target = values, [0] * n
    width = 1
    while width < n:
        for start in range(0, n, 2 * width):
            mid = min(start + width, n)
            end = min(start + 2 * width, n)
            left, right = start, mid
            for out in range(start, end):
                # On a tie take the earlier run first, preserving equal-key order.
                if right == end or (left < mid and source[left] <= source[right]):
                    target[out] = source[left]
                    left += 1
                else:
                    target[out] = source[right]
                    right += 1
        source, target = target, source
        width *= 2

    if source is not values:
        values[:] = source
    return values
