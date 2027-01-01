[Back to Algorithms](../README.md)

# Sorting

Each implementation exposes `sort(values)`. It sorts signed integers in ascending order **in place** and returns the same list. For example, `[3, -1, 3, 0]` becomes `[-1, 0, 3, 3]`. The choice depends on how ordered the data is, how much workspace is available and whether ties must keep their original order.

## Time and Space Complexity Chart

| Algorithm | Best | Average | Worst | Extra space | Stable | Useful for |
| --- | --- | --- | --- | --- | --- | --- |
| [Bubble Sort](./bubble_sort/BubbleSort.md) | O(n) | O(n²) | O(n²) | O(1) | Yes | Adjacent swaps |
| [Insertion Sort](./insertion_sort/InsertionSort.md) | O(n) | O(n²) | O(n²) | O(1) | Yes | Nearly sorted readings |
| [Selection Sort](./selection_sort/SelectionSort.md) | O(n²) | O(n²) | O(n²) | O(1) | No | Limited swaps |
| [Heap Sort](./heap_sort/HeapSort.md) | O(n) with ties | O(n log n) | O(n log n) | O(1) | No | Bounded memory |
| [Merge Sort](./merge_sort/MergeSort.md) | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | Stable merging |
| [Quick Sort](./quick_sort/QuickSort.md) | O(n) with ties | O(n log n) expected | O(n²) | O(log n) | No | Many equal keys |
| [Counting Sort](./counting_sort/CountingSort.md) | O(n + R) | O(n + R) | O(n + R) | O(R) | Keys only | Bounded integers |

Here `n` is the length and `R = max − min + 1` is the integer span. The counting row describes dense keys. Sparse keys use stable byte-wise counting passes to bound memory. A stable sort preserves the order of records with equal keys. The dense counter reconstructs integers, so it carries no record identity. The heap and quicksort best cases above allow equal values.

## Working through an example

For `[3, 1, 2]`, bubble sort moves the largest value to the end in the first pass. Insertion sort builds `[1, 3]` first, then makes room for `2`. Selection sort places `1` in the first slot and then places `2` in the second. These intermediate states explain why identical answers can have very different costs.

[Step through an example](../explorer.html#sorting) in a browser from a local copy.

## Running the tests

From the repository root, run the [suite](./tests.py). Every implementation receives its own copy of each [saved case](./test_cases.json).

```shell
python algorithms/sorting/tests.py
```

The tests also enumerate short lists over three values and compare seeded inputs against Python’s `sorted`. Individual algorithm pages show how to run just one implementation.
