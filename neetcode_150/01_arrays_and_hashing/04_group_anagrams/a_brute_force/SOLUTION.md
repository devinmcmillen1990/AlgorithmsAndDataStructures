[Arrays and Hashing](../../README.md) / [Group Anagrams](../PROBLEM.md)

# Group Anagrams - Brute Force

Build a `Counter` for each incoming word. It maps each letter to its number of occurrences. Compare it with the counter for the first word in each existing group. On a match, append the word and stop searching.

The `else` belongs to the inner `for` loop. It creates a new group only when the loop finishes without a `break`, including when there are no groups yet.

```python
from collections import Counter
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = []
        for word in strs:
            counts = Counter(word)
            for group in groups:
                if counts == Counter(group[0]):
                    group.append(word)
                    break
            else:
                groups.append([word])
        return groups
```

Let `n` be the number of words and `k` the maximum word length. If every word starts a new group, the algorithm makes `n(n - 1) / 2` comparisons. Recounting the representative word gives `O(n^2 * (k + 1))` worst-case time. The `+ 1` accounts for work even on an empty word.

The two counters each hold at most 26 letters, so the algorithm uses `O(1)` auxiliary space beyond the `O(n)` output lists and word references.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why compare only the first word in a group? | All members have the same letter counts. If the new word matches that representative, it matches every member. |
| Why wait until the loop finishes to create a group? | A word may match a later group. Given `cat`, `dog`, and `god`, the last word fails the first comparison but belongs with `dog`. |
| Would a set of letters work? | A set loses counts. For instance, `aab` and `abb` have the same letters. A [frozenset of letter-count pairs](../d_counter_and_frozen_set/SOLUTION.md) keeps their counts distinct. |
| Can you avoid scanning the existing groups? | Yes. [Use each sorted word as a dictionary key](../b_sorting_and_hash_table/SOLUTION.md) to look up the group directly. |

[Back to Group Anagrams](../PROBLEM.md)
