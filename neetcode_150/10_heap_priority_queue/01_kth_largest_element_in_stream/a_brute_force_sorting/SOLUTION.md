[Heap / Priority Queue](../../README.md) / [Kth Largest Element in a Stream](../PROBLEM.md)

# Kth Largest Element in a Stream - Brute Force Sorting

Keep every value seen so far. The constructor copies `nums` so that adding values to the stream leaves the caller's list unchanged. Each call to `add` appends the new value to `self.nums`, then `sorted(self.nums)` builds a temporary list in ascending order.

The largest value is at index `-1`, the second largest at `-2`, and the kth largest at `-k`. Every occurrence gets its own position, so the same lookup works when several values tie.

## Worked Example

Start with `k = 3` and `nums = [4, 5, 8, 2]`. Count three positions from the right in each sorted copy.

| Call | Sorted copy | Return | Notes |
| --- | --- | --- | --- |
| `add(3)` | `[2, 3, 4, 5, 8]` | `4` | The three largest values are 8, 5, and 4. |
| `add(4)` | `[2, 3, 4, 4, 5, 8]` | `4` | Another 4 leaves the third largest value unchanged. |
| `add(5)` | `[2, 3, 4, 4, 5, 5, 8]` | `5` | The two copies of 5 occupy ranks 2 and 3. |
| `add(10)` | `[2, 3, 4, 4, 5, 5, 8, 10]` | `5` | One copy of 5 still occupies rank 3. |
| `add(9)` | `[2, 3, 4, 4, 5, 5, 8, 9, 10]` | `8` | Only 10 and 9 are larger than 8. |

## Python Solution

[View the Python source](./brute_force_sorting_solution.py)

```python
from typing import List


class BruteForceSortingSolution:
    def __init__(self, k: int, nums: List[int]) -> None:
        self.k = k
        self.nums = nums.copy()

    def add(self, val: int) -> int:
        self.nums.append(val)
        return sorted(self.nums)[-self.k]
```

## Time and Space Complexity

Let `n` be the initial length of `nums` and `m` the number of values in the stream after the current insertion.

- **Initialization takes `O(n)` time and space.** The constructor copies the initial list once.
- **Each `add` takes `O(m log m)` time in the worst case.** Appending costs `O(1)` amortized time, and indexing costs `O(1)`. Sorting all `m` values dominates the update.
- **Space is `O(m)`.** The object retains all `m` values. Each call also uses `O(m)` temporary space for the sorted copy, which can be released after the lookup.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why does the code append before sorting? | The new value participates in the current ranking. In the example, `add(9)` immediately changes the answer from 5 to 8. |
| Would a set make this simpler? | A set loses repeated values. For `[8, 5, 5, 4]`, the third largest value is 5, while the third largest distinct value is 4. |
| Could we keep the list sorted between calls? | Yes. Binary search finds the insertion point in `O(log m)` time, but shifting elements in a Python list can still take `O(m)` time. |
| Do we need the entire stream when `k` is fixed? | The [min heap of size k](../b_min_heap_of_size_k/SOLUTION.md) keeps just the largest `k` values and returns the smallest of those. |
| Can a small arrival be handled in constant time? | The [optimized min heap](../c_min_heap_optimized/SOLUTION.md) skips an incoming value when the heap is full and the value is at most the current kth largest. |

[Back to Kth Largest Element in a Stream](../PROBLEM.md)
