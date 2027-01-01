[Back to String Matching](../README.md)

# All Overlapping Occurrences

## Problem

Given a string and a nonempty pattern, return every starting index in increasing order. Matches may overlap. Characters are case-sensitive.

## Examples

```text
occurrences("ababa", "aba")  →  [0, 2]
occurrences("aaaa", "aa")  →  [0, 1, 2]
```

## Solution

KMP reuses the longest matching suffix after each match or mismatch. Matching “aba” inside “ababa” leaves the last “a” available to begin a second occurrence at index 2. Every fallback decreases the matched length, so their total is linear.

### First example, step by step

```text
text       a b a b a
match 0    a b a
match 2        a b a
               ↑
       A suffix of length 1 is already a matched prefix.
```

**Complexity.** O(n + m) time for text length n and pattern length m, with O(m) workspace plus output.

## Python solution

[View the source](./overlapping_matches.py) · [Shared implementation](../string_matching.py)

```python
from algorithms.string_matching.string_matching import prefix_lengths


def occurrences(text: str, pattern: str) -> list[int]:
    if not pattern:
        raise ValueError("The pattern must be nonempty")
    prefix = prefix_lengths(pattern)
    matched = 0
    starts = []
    for i, c in enumerate(text):
        while matched and pattern[matched] != c:
            matched = prefix[matched - 1]
        if pattern[matched] == c:
            matched += 1
        if matched == len(pattern):
            starts.append(i + 1 - matched)
            matched = prefix[matched - 1]
    return starts
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/string_matching/tests.py TestStringMatching.test_overlapping_matches
```
