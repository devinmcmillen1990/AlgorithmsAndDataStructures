[Back to Backtracking](../README.md)

# Subsets

[View this problem on NeetCode](https://neetcode.io/problems/subsets/question?list=neetcode150)

**Topics** Array, Backtracking, Bit Manipulation

Given a list of distinct integers `nums`, return its power set, the collection of all its subsets. Include the empty subset and the full list. Each subset must appear exactly once.

The order of the results can vary. The order of elements within a subset also has no effect on which subset it represents. For example, `[1, 3]` and `[3, 1]` count as the same subset.

## Examples

```text
Input: nums = [1, 2, 3]
Output: [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]

Input: nums = [7]
Output: [[], [7]]

Input: nums = [2, -1]
Output: [[], [2], [-1], [2, -1]]
```

Each of the `n` elements can be included or left out independently. That gives `2^n` subsets. In the first example, four subsets contain `3` and four leave it out.

## Constraints

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`
- All values in `nums` are distinct.

## Solutions

- [Include or Exclude](./a_backtracking_include_or_exclude/SOLUTION.md)
- [Backtracking with a For Loop](./b_backtracking_with_for_loop/SOLUTION.md)

Both solutions use `[1, 2, 3]` in their walkthroughs. The first saves a subset after deciding on every element. The second saves a subset each time it enters a recursive call.

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test both solutions.

```shell
python 09_backtracking/01_subsets/tests.py
```

Each solution runs every case in [`test_cases.json`](./test_cases.json). For lengths 6 through 10, the tests use `itertools.combinations` to generate the expected subsets, including all 1,024 subsets at the maximum length. The tests accept different orderings and check that each expected subset appears exactly once.
