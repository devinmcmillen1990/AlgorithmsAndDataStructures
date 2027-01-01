def sort(values: list[int]) -> list[int]:
    """Place the smallest remaining value at each position."""
    for start in range(len(values) - 1):
        smallest = start
        for i in range(start + 1, len(values)):
            if values[i] < values[smallest]:
                smallest = i
        if smallest != start:
            values[start], values[smallest] = values[smallest], values[start]
    return values
