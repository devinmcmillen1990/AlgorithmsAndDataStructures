[Back to Arrays and Hashing](../README.md)

# Contains Duplicates

**Topics** Array, Hash Set, Sorting, Bitmap

Given an integer array `nums`, return `true` if any value appears more than once. Otherwise, return `false`.

## Examples

```text
Input: nums = [1, 2, 3, 3]
Output: true

Input: nums = [1, 2, 3, 4]
Output: false
```

## Constraints

- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Solutions

- [Brute Force](./a_brute_force/SOLUTION.md)
- [Hash Set](./b_hash_set/SOLUTION.md)
- [Hash Set Cardinality](./c_hash_set_cardinality/SOLUTION.md)
- [Sorting](./d_sorting/SOLUTION.md)
- [Bitmap](./e_bitmap/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command.

```shell
python 01_arrays_and_hasing/01_contains_duplicates/tests.py
```

Each solution has its own unit test. To test a new case against all solutions, append an object with a descriptive `name`, an `input` array, and a boolean `expected` value to [`tests_cases.json`](./tests_cases.json).
