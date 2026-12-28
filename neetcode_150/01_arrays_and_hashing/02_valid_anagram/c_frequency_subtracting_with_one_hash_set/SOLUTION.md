[Arrays and Hashing](../../README.md) / [Valid Anagram](../PROBLEM.md)

# Valid Anagram - Frequency Subtraction with One Hash Table

Count each letter in `s`. As you scan `t`, each letter uses one remaining occurrence from the dictionary. If the letter is missing or its count is already zero, return `False` before subtracting.

For example, with `s = "aab"` and `t = "abb"`, the first `b` in `t` uses the only available `b`. The second `b` has no match.

```python
class FrequencySubtractingWithOneHashTableSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        frequencies = {}
        for char in s:
            frequencies[char] = frequencies.get(char, 0) + 1
        for char in t:
            if frequencies.get(char, 0) == 0:
                return False
            frequencies[char] -= 1
        return True
```

For two strings of length `n`, the scans take `O(n)` time on average. The dictionary uses `O(k)` extra space for the `k` distinct letters in `s`. Here `k` is at most 26, so extra space is `O(1)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why can you return `True` without checking every count at the end? | Equal lengths guarantee one subtraction for every increment. The counts sum to zero, and none can be negative, so every count must be zero. |
| What would go wrong without the length check? | With `s = "aab"` and `t = "ab"`, every subtraction succeeds, but one `a` remains unused. |
| When can this finish earlier than counting both strings? | After counting `s`, the first unavailable letter in `t` proves a mismatch. The [two-table solution](../b_frequency_counting_with_two_hash_tables/SOLUTION.md) finishes both counts before comparing them. |
| Can we avoid hashing for lowercase English letters? | Yes. [Use one array](../d_frequency_subtracting_with_one_array/SOLUTION.md) with one slot for each letter from `a` through `z`. |

[Back to Valid Anagram](../PROBLEM.md)
