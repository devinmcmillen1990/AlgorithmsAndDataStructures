[Back to Stack](../README.md)

# Valid Parentheses

[View this problem on NeetCode](https://neetcode.io/problems/validate-parentheses/question?list=neetcode150)

**Topics** String, Stack

Given a string `s` of round, square, and curly brackets, return `True` if the brackets are properly paired and nested. Otherwise, return `False`.

Each closing bracket must match the most recent opening bracket that is still unmatched. Every opening bracket must have a partner by the end of the string.

## Examples

```text
Input: s = "[]"
Output: True

Input: s = "([{}])"
Output: True

Input: s = "[(])"
Output: False

Input: s = "([]{})"
Output: True
```

In `"[(])"`, the opening `(` is still waiting for `)` when `]` appears. Counting each type of bracket would miss this error.

## Constraints

- `1 <= s.length <= 10,000`
- Every character in `s` is one of `(`, `)`, `[`, `]`, `{`, or `}`.

## Solutions

- [Brute Force String Replacement](./a_brute_force_string_replacement/SOLUTION.md)
- [Stack and Character Map](./b_stack_and_character_map/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test both solutions.

```shell
python 06_stack/01_valid_parentheses/tests.py
```

Each solution runs every case in [`test_cases.json`](./test_cases.json) and two 10,000-character inputs. One nests 5,000 pairs and the other has a mismatch at the final character.
