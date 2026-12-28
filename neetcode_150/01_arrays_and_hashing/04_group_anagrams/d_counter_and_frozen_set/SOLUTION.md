[Arrays and Hashing](../../README.md) / [Group Anagrams](../PROBLEM.md)

# Group Anagrams - Counter and Frozenset

Count the letters in a word with `Counter`. Its `items()` view supplies `(letter, count)` pairs. A `frozenset` of those pairs is hashable and ignores their order, so the dictionary gives anagrams the same group.

For example, `aab` and `baa` both produce the pairs `('a', 2)` and `('b', 1)`, even though the letters first appear in different orders.

```python
from collections import Counter
from typing import List


class CounterAndFrozenSetSolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            key = frozenset(Counter(word).items())
            if key in anagrams:
                anagrams[key].append(word)
            else:
                anagrams[key] = [word]
        return list(anagrams.values())
```

Let `n` be the number of words, `L` the total number of letters, and `g` the number of groups. Counting the letters and freezing the pairs takes `O(L + n)` time on average. Each key contains at most 26 pairs, so the dictionary uses `O(g)` space. Including the output lists and their word references, extra space is `O(n)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why not use `Counter` itself as the key? | A `Counter` is mutable and unhashable. The [brute-force solution](../a_brute_force/SOLUTION.md) can compare counters directly because it never uses them as keys. |
| Why not use `frozenset(word)`? | It discards repeated letters. `aab` and `abb` would share a key even though the counts differ. |
| Would `tuple(Counter(word).items())` work? | The tuple preserves insertion order. `ab` and `ba` would give different tuples. A `frozenset` compares the pairs independently of order. |
| When is a frequency tuple a good alternative? | For a fixed alphabet, a [26-element tuple](../c_character_frequency_tuple/SOLUTION.md) gives every letter a known position and avoids building a set of pairs. |

[Back to Group Anagrams](../PROBLEM.md)
