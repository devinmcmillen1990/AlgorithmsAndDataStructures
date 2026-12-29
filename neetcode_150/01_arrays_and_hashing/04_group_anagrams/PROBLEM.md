[Back to Arrays and Hashing](../README.md)

# Group Anagrams

[View this problem on NeetCode](https://neetcode.io/problems/anagram-groups/question?list=neetcode150)

**Topics** Array, Hash Table, Sorting, String

Given an array of strings `strs`, group the anagrams together. Include every input word as many times as it appears. Both the groups and the words within each group may appear in any order.

Two words are anagrams if each letter appears the same number of times in both words.

## Examples

```text
Input: strs = ["act", "pots", "tops", "cat", "stop", "hat"]
Output: [["hat"], ["act", "cat"], ["stop", "pots", "tops"]]

Input: strs = ["x"]
Output: [["x"]]

Input: strs = [""]
Output: [[""]]

Input: strs = ["cat", "act", "cat", "dog"]
Output: [["cat", "act", "cat"], ["dog"]]
```

## Constraints

- `1 <= strs.length <= 10000`
- `0 <= strs[i].length <= 100`
- `strs[i]` is made up of lowercase English letters.

## Solutions

- [Brute Force](./a_brute_force/SOLUTION.md)
- [Sorting and Hash Table](./b_sorting_and_hash_table/SOLUTION.md)
- [Character Frequency Tuple](./c_character_frequency_tuple/SOLUTION.md)
- [Counter and Frozenset](./d_counter_and_frozen_set/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test every solution against [`test_cases.json`](./test_cases.json).

```shell
python 01_arrays_and_hashing/04_group_anagrams/tests.py
```
