[Back to Heap / Priority Queue](../README.md)

# Kth Largest Element in a Stream

[View this problem on NeetCode](https://neetcode.io/problems/kth-largest-integer-in-a-stream/question?list=neetcode150)

**Topics** Heap (Priority Queue), Data Stream, Design

Implement `KthLargest(k, nums)` to track the value at rank `k` as new integers arrive. Start with the values in `nums`. Each call to `add(val)` inserts `val` and returns the kth largest value among all numbers seen so far, including the new one.

Count from the largest value starting at rank 1. Each occurrence occupies its own position. For example, the two largest values in `[1, 2, 3, 3]` are both `3`.

## Examples

Each example starts a new stream. Call `add` once for each value in `additions`, in order. The output lists only the return values of those calls.

```text
Input: k = 3, nums = [1, 2, 3, 3], additions = [3, 5, 6, 7, 8]
Output: [3, 3, 3, 5, 6]

Input: k = 3, nums = [4, 5, 8, 2], additions = [3, 4, 5, 10, 9]
Output: [4, 4, 5, 5, 8]

Input: k = 1, nums = [], additions = [-5, -9, 0, 6, 6, 4]
Output: [-5, -5, 0, 6, 6, 6]
```

In the second example, adding another `5` makes the three largest values `[8, 5, 5]`. Adding `10` changes them to `[10, 8, 5]`, so the third largest value stays at `5`.

## Constraints

- `1 <= k <= 1,000`
- `0 <= nums.length <= 1,000`
- `-1,000 <= nums[i], val <= 1,000`
- There are at most 10,000 calls to `add`.
- Each call to `add` has at least `k` values to rank after insertion. The initial list can therefore contain just `k - 1` values.

## Solutions

- [Brute Force Sorting](./a_brute_force_sorting/SOLUTION.md)
- [Min Heap of Size K](./b_min_heap_of_size_k/SOLUTION.md)
- [Optimized Min Heap](./c_min_heap_optimized/SOLUTION.md)

All three walkthroughs use the second example. The repository gives each implementation a distinct class name. When submitting one on NeetCode, name the class `KthLargest`.

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test all three solutions.

```shell
python 10_heap_priority_queue/01_kth_largest_element_in_stream/tests.py
```

Each solution starts a fresh stream for every case in [`test_cases.json`](./test_cases.json). The tests check the answer after every addition. Additional cases cover the maximum rank and initial length, 10,000 consecutive updates, and two independent streams initialized from the same list.
