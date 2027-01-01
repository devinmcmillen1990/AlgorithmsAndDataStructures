def sort(values: list[int]) -> list[int]:
    """Insert each value into the sorted prefix."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        while j and values[j - 1] > current:
            values[j] = values[j - 1]
            j -= 1
        values[j] = current
    return values
