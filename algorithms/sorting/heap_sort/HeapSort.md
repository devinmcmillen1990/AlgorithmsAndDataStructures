[Back to Sorting](../README.md)

# Heap Sort

## Problem

Sort an array with constant auxiliary space and a worst-case guarantee of O(n log n) comparisons.

## Solution

Treat index i as the parent of 2i + 1 and 2i + 2. Build a max heap from the last parent upward. Exchange its root with the last live element, shrink the heap and repair the path down from the new root.

```text
[2, 4, 1, 3] → [4, 3, 1, 2] → [3, 2, 1 | 4] → [2, 1 | 3, 4] → [1, 2, 3, 4]
```

The bar separates the heap from the sorted suffix. Heap construction is linear because most nodes are near the leaves. Each removal touches at most one root-to-leaf path. With all keys equal, each repair stops immediately.

**Complexity.** The worst case takes O(n log n) time and O(1) auxiliary space.

## Python solution

[View the source](./sort.py) · [Shared cases](../test_cases.json)

```python
def sort(values: list[int]) -> list[int]:
    """Build a max heap, then move each maximum to its final position."""
    def sift_down(root: int, end: int) -> None:
        # The heap occupies [0, end). Swap with the larger child to fix both edges.
        while (child := 2 * root + 1) < end:
            if child + 1 < end and values[child + 1] > values[child]:
                child += 1
            if values[root] >= values[child]:
                break
            values[root], values[child] = values[child], values[root]
            root = child

    n = len(values)
    for root in range(n // 2 - 1, -1, -1):
        sift_down(root, n)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift_down(0, end)
    return values
```

## Running the tests

From the repository root, run this implementation against the [shared suite](../tests.py).

```shell
python algorithms/sorting/tests.py TestSorting.test_heap_sort
```
