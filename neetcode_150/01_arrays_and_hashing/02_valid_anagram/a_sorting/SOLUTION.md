[Arrays and Hashing](../../README.md) / [Valid Anagram](../PROBLEM.md)

# Valid Anagram - Sorting

Sorting puts equal letters next to each other and preserves every occurrence. For example, both `racecar` and `carrace` become `aaccerr`. The sorted lists match exactly when every letter occurs equally often in both strings.

```python
class SortingSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)
```

For two strings of length `n`, sorting takes `O(n log n)` time in the worst case. Python's `sorted()` creates two lists of characters, so the solution uses `O(n)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why check the lengths first? | Rearranging letters preserves length. Python can reject unequal lengths in `O(1)` time before allocating either list. |
| Would comparing sets of letters work? | No. `aab` and `abb` have the same set of letters, but their counts differ. [Two frequency tables](../b_frequency_counting_with_two_hash_tables/SOLUTION.md) preserve those counts. |
| Can you solve this in linear time? | Yes. For lowercase English letters, [use an array of 26 counts](../d_frequency_subtracting_with_one_array/SOLUTION.md) and scan each string once. |
| How could you group a list of words into anagrams? | Use `"".join(sorted(word))` as a dictionary key. Append each word to the list for its key. |

[Back to Valid Anagram](../PROBLEM.md)
