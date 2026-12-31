[Heap / Priority Queue](../../README.md) / [Kth Largest Element in a Stream](../PROBLEM.md)

# Kth Largest Element in a Stream - Optimized Min Heap

Once the heap holds `k` values, its root is the smallest value that made the top `k`. We can use that value as a cutoff. If the heap contains `[4, 5, 8]`, adding 3 leaves the top three unchanged. Adding another 4 also leaves them unchanged. Both calls can return 4 after just a comparison.

The constructor and `add` share the `_offer` helper. It handles three cases.

- **The heap has fewer than `k` entries.** Push the value. Every value counts while the heap is filling.
- **The heap is full and `val > self.heap[0]`.** Call `heapq.heapreplace` to remove the old minimum and put the new value into the heap in one operation.
- **The heap is full and `val <= self.heap[0]`.** Keep the heap as it is. Even a tie would only exchange one copy of the same value for another.

After `_offer` finishes, `add` reads the current root. The problem guarantees that the heap is full by the time the first answer is needed.

## Worked Example

Start with `k = 3` and `nums = [4, 5, 8, 2]`. The constructor pushes 4, 5, and 8. It skips 2 because the heap is full and 2 is below the root.

| Call | Action | Heap after the call | Return | Notes |
| --- | --- | --- | --- | --- |
| `add(3)` | Skip | `[4, 5, 8]` | `4` | The new value is below the cutoff. |
| `add(4)` | Skip | `[4, 5, 8]` | `4` | A tie leaves the top three unchanged. |
| `add(5)` | Replace 4 | `[5, 5, 8]` | `5` | Another 5 is worth keeping because it beats 4. |
| `add(10)` | Replace 5 | `[5, 10, 8]` | `5` | A second 5 remains, so the answer stays at 5. |
| `add(9)` | Replace 5 | `[8, 10, 9]` | `8` | The new root is the third largest value. |

The [push-and-pop solution](../b_min_heap_of_size_k/SOLUTION.md) finishes with `[8, 9, 10]`. Both arrangements are valid min-heaps. They contain the same three values and place the smallest one at the root.

## Python Solution

[View the Python source](./min_heap_optimized_solution.py)

```python
import heapq
from typing import List


class MinHeapOptimizedSolution:
    def __init__(self, k: int, nums: List[int]) -> None:
        self.k = k
        self.heap = []
        for num in nums:
            self._offer(num)

    def add(self, val: int) -> int:
        self._offer(val)
        return self.heap[0]

    def _offer(self, val: int) -> None:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heapreplace(self.heap, val)
```

## Time and Space Complexity

Let `n = len(nums)` at construction.

- **Initialization takes `O(n log(k + 1))` time in the worst case.** The helper processes all `n` values. Each push or replacement costs at most `O(log(k + 1))`.
- **Each `add` takes `O(1)` time for a skipped value and `O(log(k + 1))` time in the worst case.** A skipped value requires only a size check, a comparison, and a root lookup. A replacement may move a value down the height of the heap.
- **Space is `O(k)`.** The heap holds at most `k` entries, and the helper uses `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why check the size before comparing with the root? | An empty heap has no root. A partially filled heap still needs every value, even one smaller than its current minimum. |
| Does the strict `>` comparison lose duplicates? | No. A duplicate above the cutoff still enters the heap. A duplicate equal to the cutoff would replace an identical value and leave every rank unchanged. |
| Why guard `heapreplace` with a comparison? | It always removes the old root. Replacing 4 with 3 in `[4, 5, 8]` would incorrectly lower the answer to 3. |
| Could we use `heappushpop` instead? | Yes. Once the heap is full, `heapq.heappushpop(self.heap, val)` discards the smaller of the incoming value and the old root. Read the resulting root for the answer. |
| How much history can we discard? | Keeping the largest `k` values is sufficient while the stream only grows and the rank stays fixed. [Brute force sorting](../a_brute_force_sorting/SOLUTION.md) stores every value. |

[Back to Kth Largest Element in a Stream](../PROBLEM.md)
