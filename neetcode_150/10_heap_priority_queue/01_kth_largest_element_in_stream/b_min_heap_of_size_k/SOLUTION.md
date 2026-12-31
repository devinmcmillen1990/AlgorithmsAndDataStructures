[Heap / Priority Queue](../../README.md) / [Kth Largest Element in a Stream](../PROBLEM.md)

# Kth Largest Element in a Stream - Min Heap of Size K

Suppose the three largest values so far are `8`, `5`, and `4`. To answer a query for the third largest, we need the **smallest of those three**. A min-heap puts that value at the root, `self.heap[0]`.

The constructor and `add` use the same rule. Push the incoming value onto the heap. If that gives us `k + 1` entries, pop the smallest one. The remaining entries are the largest `k` values seen so far, including duplicates.

Why can we discard the popped value? There are already `k` retained values at least as large as it. Adding more numbers can only maintain or raise the kth largest value, so that discarded occurrence will never be needed again.

## Worked Example

Start with `k = 3` and `nums = [4, 5, 8, 2]`. The first three pushes fill the heap. Pushing 2 creates a fourth entry, so the constructor pops 2 and leaves `[4, 5, 8]`.

The table shows the Python heap after each update. The first entry is always the minimum. The other entries can appear in different orders.

| Call | Popped | Heap after the call | Return | Notes |
| --- | --- | --- | --- | --- |
| `add(3)` | `3` | `[4, 5, 8]` | `4` | The incoming value is the smallest, so it leaves immediately. |
| `add(4)` | `4` | `[4, 5, 8]` | `4` | Of the two copies of 4, one remains. |
| `add(5)` | `4` | `[5, 5, 8]` | `5` | Both copies of 5 now belong in the top three. |
| `add(10)` | `5` | `[5, 10, 8]` | `5` | One 5 leaves and the other stays at the root. |
| `add(9)` | `5` | `[8, 9, 10]` | `8` | The smallest of the three retained values is now 8. |

## Python Solution

[View the Python source](./min_heap_of_size_k_solution.py)

```python
import heapq
from typing import List


class MinHeapOfSizeKSolution:
    def __init__(self, k: int, nums: List[int]) -> None:
        self.k = k
        self.heap = []
        for num in nums:
            heapq.heappush(self.heap, num)
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
```

## Time and Space Complexity

Let `n = len(nums)` at construction. The heap grows to at most `k + 1` entries during a push, so its height depends on `k` even as the stream grows.

- **Initialization takes `O(n log(k + 1))` time.** Each initial value causes one push and at most one pop.
- **Each `add` takes `O(log(k + 1))` time.** A push and a pop each follow at most one path through the heap. Reading the root takes `O(1)` time.
- **Space is `O(k)`.** The heap retains at most `k` entries between calls. Each update needs `O(1)` extra space beyond the heap.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why use a min-heap for a largest-value problem? | Among the largest `k` values, the minimum is exactly rank `k`. A max-heap over those same values would expose rank 1. |
| What if the constructor receives only `k - 1` numbers? | Keep them all. The first `add` fills the heap before the method reads its root. |
| Could we pop the root to read the answer? | Popping would remove a value needed for later calls. Indexing `self.heap[0]` reads it without changing the heap. |
| Can we avoid pushing a value that will immediately be removed? | The [optimized min heap](../c_min_heap_optimized/SOLUTION.md) compares the incoming value to the root before changing a full heap. |
| What if a later query asks for a larger rank? | Increasing `k` may require discarded values. The [sorting solution](../a_brute_force_sorting/SOLUTION.md) keeps the full history, so it could answer other valid ranks. |

[Back to Kth Largest Element in a Stream](../PROBLEM.md)
