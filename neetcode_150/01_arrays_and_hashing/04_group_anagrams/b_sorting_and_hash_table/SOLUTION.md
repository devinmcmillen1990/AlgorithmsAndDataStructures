[Arrays and Hashing](../../README.md) / [Group Anagrams](../PROBLEM.md)

# Group Anagrams - Sorting and Hash Table

Sort the letters in each word and join them into a string. Anagrams have the same sorted string because sorting preserves every occurrence of each letter. For example, `pots`, `tops`, and `stop` all produce the key `opst`.

Append the original word to the list for its key. Return the lists so the output retains the original spellings and any duplicates.

```python
from typing import List


class SortingAndHashTableSolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            sorted_word = ''.join(sorted(word))
            if sorted_word not in anagrams:
                anagrams[sorted_word] = [word]
            else:
                anagrams[sorted_word].append(word)
        return list(anagrams.values())
```

Let `n` be the number of words, `k` the maximum word length, and `g` the number of groups. With average-case dictionary operations, sorting gives an overall time bound of `O(nk log k)` for `k >= 2`. If all words are empty or single letters, the work is `O(n)`.

The dictionary stores up to `g` keys of length at most `k`. Sorting one word uses `O(k)` temporary space. Including the output lists, total extra space is `O(n + gk)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why join the result of `sorted()`? | `sorted()` returns a list, which cannot serve as a dictionary key. Joining its letters produces a hashable string. |
| What key does an empty word produce? | It produces `""`. Each empty input word contributes one entry to that group. |
| Why is a dictionary useful here? | The [brute-force approach](../a_brute_force/SOLUTION.md) may check every existing group. A dictionary finds the list for a computed key in one lookup. |
| Can you avoid sorting each word? | Yes. For lowercase English letters, a [tuple of 26 counts](../c_character_frequency_tuple/SOLUTION.md) can identify the group in one pass over each word. |

[Back to Group Anagrams](../PROBLEM.md)
