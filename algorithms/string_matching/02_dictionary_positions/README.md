[Back to String Matching](../README.md)

# Dictionary Positions

## Problem

Given a text and nonempty lowercase English keywords, return one list of starting indices per keyword in input order. Duplicate keywords have separate entries. Treat non-lowercase characters as separators.

## Examples

```text
positions("ushers", ["he", "she", "hers"])  →  [[2], [1], [2]]
positions("a-a", ["a", "aa", "a"])  →  [[0, 2], [], [0, 2]]
```

## Solution

Search for all keywords in a single pass through the text. A terminal link reports shorter suffixes too. Subtract the matched word length from the exclusive end to recover its starting index.

### First example, step by step

```text
index      0 1 2 3 4 5
text       u s h e r s
he             h e       exclusive end 4 − length 2 = start 2
she          s h e       exclusive end 4 − length 3 = start 1
hers           h e r s   exclusive end 6 − length 4 = start 2
```

**Complexity.** O(L + n + z) time for total word length L, text length n and z matches, with O(L) workspace plus output for the fixed alphabet.

## Python solution

[View the source](./dictionary_positions.py) · [Shared implementation](../string_matching.py)

```python
from algorithms.string_matching.string_matching import DictionaryMatcher


def positions(text: str, words: list[str]) -> list[list[int]]:
    results: list[list[int]] = [[] for _ in words]
    for end, i in DictionaryMatcher(words).matches(text):
        results[i].append(end - len(words[i]))
    return results
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/string_matching/tests.py TestStringMatching.test_dictionary_positions
```
