[Arrays and Hashing](../../README.md) / [Group Anagrams](../PROBLEM.md)

# Group Anagrams - Character Frequency Tuple

Use one counter for each lowercase English letter. The expression `ord(char) - ord('a')` maps `a` to 0 and `z` to 25. Convert the completed list of counts to a tuple and use it as a dictionary key.

For example, `aab` and `baa` both produce a tuple beginning with `(2, 1, 0, ...)`. The key for `abb` begins with `(1, 2, 0, ...)`, so it belongs to a different group.

```python
from typing import List


class CharacterFrequencyTupleSolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            counts = [0] * 26
            for char in word:
                char_index = ord(char) - ord('a')
                counts[char_index] += 1
            key = tuple(counts)
            if key in anagrams:
                anagrams[key].append(word)
            else:
                anagrams[key] = [word]
        return list(anagrams.values())
```

For `n` words containing `L` letters in total, counting takes `O(L)` time. Creating and hashing a 26-element tuple for each word brings the total to `O(L + 26n)`, or `O(L + n)` on average. With `g` groups, the dictionary keeps `g` fixed-size keys. Including the output, extra space is `O(n + 26g)`, or `O(n)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why convert the list to a tuple? | The tuple of integers is immutable and hashable. Each dictionary key keeps a fixed set of counts. |
| What happens when a word is empty? | No counts change. Every empty word uses the same all-zero tuple. |
| How does this compare with sorting? | The tuple avoids [sorting the letters](../b_sorting_and_hash_table/SOLUTION.md), but it creates 26 entries even for a one-letter word. |
| What if the alphabet is large or unknown? | A [Counter and frozenset](../d_counter_and_frozen_set/SOLUTION.md) can store just the characters that occur in each word. |

[Back to Group Anagrams](../PROBLEM.md)
