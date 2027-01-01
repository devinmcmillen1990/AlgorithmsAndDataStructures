[Back to Algorithms](../README.md)

# Searching

Each implementation exposes `search(values, target)`. Return the **first** zero-based occurrence or `-1` if missing. Keep the input unchanged. The shared input is a nondecreasing list of integers. Linear search also accepts unsorted lists. Checking the ordering inside each call would cost a full scan.

## Time and Space Complexity Chart

| Algorithm | Best | Average | Worst | Useful for |
| --- | --- | --- | --- | --- |
| [Linear Search](./linear_search/LinearSearch.md) | O(1) | O(n) | O(n) | Unordered input |
| [Binary Search](./binary_search/BinarySearch.md) | O(log n) | O(log n) | O(log n) | Sorted random access |
| [Jump Search](./jump_search/JumpSearch.md) | O(1) | O(√n) | O(√n) | Block access |
| [Exponential Search](./exponential_search/ExponentialSearch.md) | O(1) | O(log n) | O(log n) | Near the front |
| [Interpolation Search](./interpolation_search/InterpolationSearch.md) | O(1) | O(log log n)¹ | O(n) | Evenly spaced keys |
| [Ternary Search](./ternary_search/TernarySearch.md) | O(log n) | O(log n) | O(log n) | Two probes per round |

All six implementations use **O(1)** extra space. ¹ Interpolation search assumes roughly uniform distinct keys for its expected time. The binary and ternary implementations keep narrowing to the first possible match even on equality.

## Working through an example

Consider `[1, 3, 5, 5, 5, 9, 12, 15]`. A binary search for `5` first sees a match at index 4. The first possible position moves from the interval `[0, 8]` to `[0, 4]`, then `[0, 2]`, and finally `[2, 2]`. Returning at the first equality would miss index 2.

[Step through an example](../explorer.html#searching) in a browser from a local copy.

## Running the tests

From the repository root, run the [suite](./tests.py). Every implementation receives its own copy of each [saved case](./test_cases.json).

```shell
python algorithms/searching/tests.py
```

Seeded checks compare each answer with a direct first-occurrence lookup, including missing values, repeated keys and sizes just above and below powers of two.
