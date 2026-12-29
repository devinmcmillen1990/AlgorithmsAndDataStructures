[Back to Arrays and Hashing](../README.md)

# Valid Anagram

[View this problem on NeetCode](https://neetcode.io/problems/is-anagram/question?list=neetcode150)

**Topics** String, Hash Table, Array, Sorting

Given two strings `s` and `t`, return `true` if they are anagrams of each other. Otherwise, return `false`.

Two strings are anagrams if each letter appears the same number of times in both strings. The order of the letters can differ.

## Examples

```text
Input: s = "racecar", t = "carrace"
Output: true

Input: s = "jar", t = "jam"
Output: false

Input: s = "x", t = "x"
Output: true
```

## Constraints

- `1 <= s.length, t.length <= 5 * 10^4`
- `s` and `t` consist of lowercase English letters.

## Solutions

- [Sorting](./a_sorting/SOLUTION.md)
- [Frequency Counting with Two Hash Tables](./b_frequency_counting_with_two_hash_tables/SOLUTION.md)
- [Frequency Subtraction with One Hash Table](./c_frequency_subtracting_with_one_hash_set/SOLUTION.md)
- [Frequency Subtraction with One Array](./d_frequency_subtracting_with_one_array/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test every solution against [`test_cases.json`](./test_cases.json).

```shell
python 01_arrays_and_hashing/02_valid_anagram/tests.py
```
