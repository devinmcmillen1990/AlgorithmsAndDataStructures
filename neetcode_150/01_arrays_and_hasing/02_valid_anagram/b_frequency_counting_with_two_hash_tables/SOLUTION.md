[Arrays and Hashing](../../README.md) / [Valid Anagram](../PROBLEM.md)

# Valid Anagram - Frequency Counting with Two Hash Tables

Build a dictionary of letter counts for each string. Python compares dictionaries by their keys and values, regardless of insertion order. For example, `aab` and `baa` both give two occurrences of `a` and one of `b`.

```python
class FrequencyCountingWithTwoHashTablesSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s, count_t = {}, {}
        for s_char, t_char in zip(s, t):
            count_s[s_char] = count_s.get(s_char, 0) + 1
            count_t[t_char] = count_t.get(t_char, 0) + 1
        return count_s == count_t
```

For two strings of length `n` with `k` distinct letters between them, building and comparing the dictionaries takes `O(n)` time on average. The dictionaries use `O(k)` extra space, which is `O(1)` for the 26-letter alphabet.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why check the lengths before calling `zip`? | `zip` stops at the shorter string. Without the check, `ab` and `abc` would appear to match because the final `c` would be skipped. |
| How does this compare with sorting? | Counting takes linear time on average. [Sorting](../a_sorting/SOLUTION.md) takes `O(n log n)` time in the worst case and builds two lists. |
| Can you use just one dictionary? | Yes. [Count the letters in `s` and subtract those in `t`](../c_frequency_subtracting_with_one_hash_set/SOLUTION.md). Return `False` if the next letter has no remaining match. |
| Is there a standard library shortcut? | Yes. After `from collections import Counter`, return `Counter(s) == Counter(t)`. |

[Back to Valid Anagram](../PROBLEM.md)
