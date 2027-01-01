from random import randrange


def sort(values: list[int]) -> list[int]:
    """Three-way quicksort with a randomized pivot and bounded stack depth."""
    def partition(start: int, end: int) -> None:
        while end - start > 1:
            pivot = values[randrange(start, end)]
            left = i = start
            right = end
            # Smaller | equal | unexamined | larger. Only [i, right) is unknown.
            while i < right:
                if values[i] < pivot:
                    values[left], values[i] = values[i], values[left]
                    left += 1
                    i += 1
                elif values[i] > pivot:
                    right -= 1
                    values[i], values[right] = values[right], values[i]
                else:
                    i += 1

            # Recurse on the shorter side. Iterate on the longer side.
            if left - start < end - right:
                partition(start, left)
                start = right
            else:
                partition(right, end)
                end = left

    partition(0, len(values))
    return values
