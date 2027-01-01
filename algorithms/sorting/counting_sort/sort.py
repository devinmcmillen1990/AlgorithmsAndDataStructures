def _count_byte(values: list[int], low: int, shift: int) -> list[int]:
    """Stable counting pass on one byte of each nonnegative offset."""
    ends = [0] * 256
    for value in values:
        ends[((value - low) >> shift) & 255] += 1
    for i in range(1, 256):
        ends[i] += ends[i - 1]

    # Walking backward keeps the order established by less significant bytes.
    result = [0] * len(values)
    for value in reversed(values):
        digit = ((value - low) >> shift) & 255
        ends[digit] -= 1
        result[ends[digit]] = value
    return result


def sort(values: list[int]) -> list[int]:
    """Count signed integer keys without allocating an unbounded frequency table."""
    if not values:
        return values

    low, high = min(values), max(values)
    span = high - low + 1
    if span > max(4096, 8 * len(values)):
        # For sparse keys, use radix sort with a counting pass per byte.
        for shift in range(0, (high - low).bit_length(), 8):
            values[:] = _count_byte(values, low, shift)
        return values

    counts = [0] * span
    for value in values:
        counts[value - low] += 1

    out = 0
    for offset, count in enumerate(counts):
        for _ in range(count):
            values[out] = low + offset
            out += 1
    return values
