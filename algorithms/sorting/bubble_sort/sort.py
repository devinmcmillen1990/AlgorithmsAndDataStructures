def sort(values: list[int]) -> list[int]:
    """Sort in place and return the input list."""
    end = len(values) - 1
    while end > 0:
        last_swap = 0
        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                last_swap = i
        # No pair beyond the last swap can still be out of order.
        end = last_swap
    return values
