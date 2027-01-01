[Back to Sorting](../README.md)

# Counting Sort

## Problem

Reorder signed integer scores without comparing pairs. Most scores occupy a small range, but a distant outlier must not exhaust memory.

## Solution

Subtract the minimum to map every key to a nonnegative counter. Reconstruct the sequence by visiting counters in order. The index of a count tells us which key to write.

```text
[-1, 2, -1, 0] → counts [2, 1, 0, 1] for -1 through 2 → [-1, -1, 0, 2]
```

For a span above max(4096, 8n), the implementation switches to radix sorting with stable counting passes on successive bytes. Each pass keeps all previous low-byte ordering. This takes O(b(n + 256)) work and O(n + 256) space for b bytes, assuming unit-cost integer operations.

**Complexity.** The worst case takes O(n + R) time and O(R) auxiliary space on the dense path, where R is the integer span.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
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
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_counting_sort
```
