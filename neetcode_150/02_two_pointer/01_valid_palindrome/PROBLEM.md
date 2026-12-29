[Back to Two Pointers](../README.md)

# Valid Palindrome

[View this problem on NeetCode](https://neetcode.io/problems/is-palindrome/question?list=neetcode150)

**Topics** String, Two Pointers

Given a string `s`, return `true` if it reads the same forward and backward after ignoring case and removing all non-alphanumeric characters. Otherwise, return `false`.

Keep the letters `A` through `Z`, `a` through `z`, and the digits `0` through `9`. If no characters remain, the empty string is a palindrome.

## Examples

```text
Input: s = "Was it a car or a cat I saw?"
Output: true
Explanation: The remaining letters form "wasitacaroracatisaw".

Input: s = "tab a cat"
Output: false
Explanation: "tabacat" is not a palindrome.

Input: s = "0P"
Output: false
Explanation: The digit 0 and the letter p differ.
```

## Constraints

- `1 <= s.length <= 1000`
- `s` is made up of only printable ASCII characters.

## Solutions

- [Brute Force](./a_brute_force/SOLUTION.md)
- [Clean Then Use Two Pointers](./b_clean_then_left_right_pointers/SOLUTION.md)
- [String Reversal Check](./c_string_reversal_check/SOLUTION.md)
- [Two Pointers in Constant Space](./d_optimal_two_pointer/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test every solution against [`test_cases.json`](./test_cases.json).

```shell
python 02_two_pointer/01_valid_palindrome/tests.py
```
