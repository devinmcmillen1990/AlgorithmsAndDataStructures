[Back to Arrays and Hashing](../README.md)

# Two Sum

[View this problem on NeetCode](https://neetcode.io/problems/two-integer-sum/question?list=neetcode150)

**Topics** Array, Hash Table, Sorting, Two Pointers

Given an integer array `nums` and an integer `target`, return the original indices `[i, j]` such that `nums[i] + nums[j] == target` and `i < j`.

Each input has exactly one valid pair. You may use equal values at different indices. Return the smaller index first.

## Examples

```text
Input: nums = [3, 4, 5, 6], target = 7
Output: [0, 1]
Explanation: nums[0] + nums[1] == 7, so we return [0, 1].

Input: nums = [4, 5, 6], target = 10
Output: [0, 2]
Explanation: The single 5 cannot be used twice.

Input: nums = [5, 5], target = 10
Output: [0, 1]
Explanation: The two 5s occupy different indices.
```

## Constraints

- `2 <= nums.length <= 1000`
- `-10^7 <= nums[i] <= 10^7`
- `-10^7 <= target <= 10^7`

## Solutions

- [Brute Force](./a_brute_force/SOLUTION.md)
- [Sorting and Two Pointers](./b_sorting_and_two_pointers/SOLUTION.md)
- [Two-Pass Hash Map](./c_two_pass_hash_map/SOLUTION.md)
- [One-Pass Hash Map](./d_one_pass_hash_map/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test every solution against [`test_cases.json`](./test_cases.json).

```shell
python 01_arrays_and_hashing/03_two_sum/tests.py
```
