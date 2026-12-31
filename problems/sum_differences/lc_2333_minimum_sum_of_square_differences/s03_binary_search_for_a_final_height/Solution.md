# 3. Binary Search for a Final Height

[Back to Problem](../LC_2333_MinimumSumOfSquareDifferences.md)

## Idea

Each edit can reduce one absolute difference by one. Reducing a difference of `d` saves `d? - (d - 1)? = 2d - 1`, so an edit saves the most when applied to a largest remaining difference.

Think of the differences as bars. To cap every bar at height `h`, a bar of height `d` needs `max(0, d - h)` edits. Add those costs to decide whether the cap fits the budget `k1 + k2`. A higher cap always costs the same or less, so we can binary search for the lowest affordable cap.

- If the cost fits, keep this cap as a candidate and try a lower one.
- If it costs too much, discard this cap and every lower one.

After capping the bars, there are too few edits left to lower every tallest bar again. Spend each leftover edit on a different tallest bar. Each one saves `2h - 1`.

## Example

Suppose the differences are `[5, 4]` and we have two edits. A cap of 3 needs three edits, while a cap of 4 needs only one. The first edit produces `[4, 4]`. Spend the last edit on either bar to get `[3, 4]` or `[4, 3]`. Both give a score of `3? + 4? = 25`.

## Python Solution

[View the implementation](./solution.py)

```python
class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        differences = [abs(a - b) for a, b in zip(nums1, nums2)]
        k = k1 + k2
        if k >= sum(differences):
            return 0

        # Find the smallest height we can cap every difference at.
        low, high = 0, max(differences)
        while low < high:
            threshold = (low + high) // 2
            required = sum(max(0, diff - threshold) for diff in differences)
            if required <= k:
                high = threshold
            else:
                low = threshold + 1

        height = low
        used = sum(max(0, diff - height) for diff in differences)
        score = sum(min(diff, height) ** 2 for diff in differences)

        # Each leftover edit lowers a different maximum from height to height - 1.
        return score - (k - used) * (2 * height - 1)
```

## Complexity

Let `n` be the number of pairs and `D` the largest initial difference. Each check scans `n` values. Including the initial scan, the time is `O(n (1 + log(D + 1)))`. The list of differences uses `O(n)` extra space.

[Back to Problem](../LC_2333_MinimumSumOfSquareDifferences.md)
