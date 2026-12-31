[Backtracking](../../README.md) / [Subsets](../PROBLEM.md)

# Subsets - Backtracking with a For Loop

Think of `path` as a subset that is already valid. If it holds `[1]`, we can keep `[1]` as an answer and still explore `[1, 2]` or `[1, 3]`. That is why `dfs(start)` begins by saving `path.copy()`. The first call saves the empty subset.

The loop chooses which number to add next. After choosing `nums[i]`, call `dfs(i + 1)` so the next choice comes from a later position. When the call returns, `path.pop()` restores the previous subset before the loop tries another number. For example, after exploring every extension of `[1, 2]`, popping 2 lets us extend `[1]` with 3 instead.

Every subset has exactly one way to pick its indices in increasing order. Once we choose 3 in `[1, 2, 3]`, we cannot go back and add 1. This prevents a second copy of `[1, 3]` in the order `[3, 1]`.

## Worked Example

For `nums = [1, 2, 3]`, each row shows one call as it begins. The `start` argument is the first index still available to that call.

| Call | Saved subset | Notes |
| --- | --- | --- |
| `dfs(0)` | `[]` | Save the empty path before choosing any numbers. |
| `dfs(1)` | `[1]` | Choose 1 at index 0. The remaining choices are 2 and 3. |
| `dfs(2)` | `[1, 2]` | Choose 2 at index 1. Only 3 remains. |
| `dfs(3)` | `[1, 2, 3]` | Choose 3. The loop has no more indices to visit. |
| `dfs(3)` | `[1, 3]` | Pop 3, then 2. The loop in `dfs(1)` now chooses 3. |
| `dfs(2)` | `[2]` | Pop 3, then 1. The outermost loop chooses 2. |
| `dfs(3)` | `[2, 3]` | Extend `[2]` with 3. |
| `dfs(3)` | `[3]` | Pop 3, then 2. The outermost loop chooses 3 last. |

The method needs no explicit base case. When `start == len(nums)`, it saves the current path, runs zero loop iterations, and returns.

## Python Solution

[View the Python source](./backtracking_with_for_loop_solution.py)

```python
from typing import List


class BacktrackingWithForLoopSolution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def dfs(start: int) -> None:
            result.append(path.copy())
            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(i + 1)
                path.pop()  # Restore the path before trying the next choice.

        dfs(0)
        return result
```

## Time and Space Complexity

Let `n = len(nums)`.

- **Time is `O(n * 2^n)`.** Each of the `2^n` subsets corresponds to one call. Every loop iteration creates one child call, so there are `2^n - 1` iterations across the entire search. Copying the paths accounts for the extra factor of `n`. The average subset has `n / 2` elements because each number appears in half the subsets.
- **Auxiliary space is `O(n)`.** Choosing every number gives the deepest branch, with `n + 1` active calls and `n` elements in the shared path.
- **Output space is `O(n * 2^n)`.** The answer stores `2^n` lists containing `n * 2^(n - 1)` elements in total. Including the output, total space is also `O(n * 2^n)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Where does the algorithm exclude a number? | The loop can skip directly to a later choice. For example, choosing 2 first leaves out 1. The [include-or-exclude solution](../a_backtracking_include_or_exclude/SOLUTION.md) makes that decision with a separate recursive call. |
| Why pass `i + 1` instead of `start + 1`? | The loop can choose an index beyond `start`. If `start = 0` and we choose index 1, passing `start + 1` would make index 1 available again. |
| How would you return only subsets of size `k`? | Save a copy only when `len(path) == k` and return immediately from that call. Stop early if too few candidates remain to reach `k`. |
| What if the input could contain equal values? | Sort the input first. Skip a candidate when `i > start` and `nums[i] == nums[i - 1]`. This skips duplicate choices at the same depth while allowing repeated values deeper in a path. |
| Can we process one subset at a time? | Yes. A generator can `yield path.copy()` and delegate recursive calls with `yield from`. If the caller consumes each subset immediately, the generator needs only `O(n)` working space. |

[Back to Subsets](../PROBLEM.md)
