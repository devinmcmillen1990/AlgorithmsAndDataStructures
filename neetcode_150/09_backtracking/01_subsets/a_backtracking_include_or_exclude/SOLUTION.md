[Backtracking](../../README.md) / [Subsets](../PROBLEM.md)

# Subsets - Include or Exclude

Build a subset by deciding whether to keep each number. With `[1, 2, 3]`, the decisions *include*, *exclude*, *include* give `[1, 3]`. Every subset corresponds to exactly one sequence of decisions because the input values are distinct.

When `dfs(i)` begins, `path` holds the numbers chosen from the first `i` positions. The next decision is about `nums[i]`. Append it and call `dfs(i + 1)` to explore every subset that includes it given the choices so far. When that call returns, `path.pop()` undoes the choice. Calling `dfs(i + 1)` again now explores the same remaining numbers with `nums[i]` left out.

That undo step is **backtracking**. Both branches reuse one list. Once `i == len(nums)`, every decision is complete, so save a copy of `path` before the next branch changes it.

## Worked Example

For `nums = [1, 2, 3]`, the first branch includes every number. The table shows each call to `dfs(3)` in the order it saves a subset.

| Include 1? | Include 2? | Include 3? | Saved subset | Notes |
| --- | --- | --- | --- | --- |
| Yes | Yes | Yes | `[1, 2, 3]` | Follow the include branch three times. |
| Yes | Yes | No | `[1, 2]` | Pop 3 and explore the branch that leaves it out. |
| Yes | No | Yes | `[1, 3]` | Pop 2, then choose 3 again. |
| Yes | No | No | `[1]` | Pop 3. All subsets containing 1 are now saved. |
| No | Yes | Yes | `[2, 3]` | Pop 1, then include 2 and 3. |
| No | Yes | No | `[2]` | Keep 2 and leave out 3. |
| No | No | Yes | `[3]` | Pop 2 and include only 3. |
| No | No | No | `[]` | Exclude every number to reach the empty subset. |

Notice how the last four rows repeat the choices for 2 and 3 from the first four rows. The only change is whether 1 is in `path`.

## Python Solution

[View the Python source](./backtracking_include_or_exclude_solution.py)

```python
from typing import List


class BacktrackingIncludeOrExcludeSolution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def dfs(i: int) -> None:
            if i == len(nums):
                result.append(path.copy())
                return

            path.append(nums[i])
            dfs(i + 1)  # Include nums[i].
            path.pop()
            dfs(i + 1)  # Exclude nums[i].

        dfs(0)
        return result
```

## Time and Space Complexity

Let `n = len(nums)`.

- **Time is `O(n * 2^n)`.** The decision tree has `2^n` leaves. Copying a subset takes time proportional to its length. Each number appears in half the subsets, so the copies contain `n * 2^(n - 1)` elements in total. For three numbers, that is 12 elements across eight subsets.
- **Auxiliary space is `O(n)`.** The longest active branch has `n + 1` calls, and the shared `path` holds at most `n` numbers. The two branches run one after the other.
- **Output space is `O(n * 2^n)`.** The returned list keeps all `2^n` subset copies and their elements. This also gives the total space when the output is included.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why do both recursive calls advance to `i + 1`? | Both have already decided what to do with `nums[i]`. The next decision concerns the following number. |
| What happens if we append `path` directly? | Every entry refers to the same list. Once backtracking removes all the numbers, every entry appears empty. |
| Why wait until the last decision to save a subset? | Leaving a number out keeps the same `path` at the next level. Saving at every call in this decision tree would record some subsets repeatedly. |
| Can we count the subsets without building them? | Yes. For distinct inputs, return `2 ** len(nums)`. Each additional number doubles the count. |
| Can we avoid a separate call for excluding each number? | The [for-loop solution](../b_backtracking_with_for_loop/SOLUTION.md) chooses the next number to include. Moving to a later index skips the earlier candidates. |

[Back to Subsets](../PROBLEM.md)
