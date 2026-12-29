[Back to Binary Search](../README.md)

# Binary Search

[View this problem on NeetCode](https://neetcode.io/problems/binary-search/question?list=neetcode150)

**Topics** Array, Binary Search

Given a strictly increasing array of integers `nums`, find the zero-based index of `target`. Return `-1` if the target is absent.

The search must run in `O(log n)` time.

## Examples

```text
Input: nums = [-1, 0, 2, 4, 6, 8], target = 4
Output: 3
Explanation: nums[3] is 4.

Input: nums = [-1, 0, 2, 4, 6, 8], target = 3
Output: -1
Explanation: The value 3 falls between 2 and 4 and is absent from the array.
```

## Constraints

- `1 <= nums.length <= 10,000`
- `-10,000 < nums[i], target < 10,000`
- The values in `nums` are distinct and sorted in ascending order.

## Solutions

- [Iterative Binary Search](./a_iterative_binary_search/SOLUTION.md)
- [Recursive Binary Search](./b_recursive_binary_search/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test every solution against [`test_cases.json`](./test_cases.json).

```shell
python 04_binary_search/01_binary_search/tests.py
```
