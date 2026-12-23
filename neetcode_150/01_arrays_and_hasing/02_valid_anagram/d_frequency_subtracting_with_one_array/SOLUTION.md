[Arrays and Hashing](../../README.md) / [Valid Anagram](../PROBLEM.md)

# Valid Anagram - Frequency Subtraction with One Array

Lowercase English letters occupy consecutive character codes. Subtracting `ord('a')` maps `a` to index 0 and `z` to index 25.

Increment the corresponding count for each letter in `s`, then decrement it for each letter in `t`. A negative count means `t` uses that letter more often than `s`. If every count stays nonnegative, the equal lengths guarantee that all counts finish at zero.

```python
class FrequencySubtractingWithOneArray:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        frequencies = [0] * 26
        base = ord('a')
        for char in s:
            frequencies[ord(char) - base] += 1
        for char in t:
            index = ord(char) - base
            frequencies[index] -= 1
            if frequencies[index] < 0:
                return False
        return True
```

For two strings of length `n`, the scans take `O(n)` time in the worst case. The array always has 26 counters, so it uses `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why count all of `s` before subtracting? | With `s = "ab"` and `t = "ba"`, processing the first pair together would make the count for `b` temporarily negative. Checking it immediately would reject a valid anagram. |
| Can you process both strings in one loop? | Yes. Increment for `s` and decrement for `t` in the same loop, then check that all 26 counts are zero after the loop. |
| What if the input includes characters outside `a` through `z`? | [Use a dictionary](../c_frequency_subtracting_with_one_hash_set/SOLUTION.md) keyed by the actual characters. This also works for uppercase letters and other alphabets. |
| How does this compare with sorting? | The array takes one pass over each string and uses constant extra space. [Sorting](../a_sorting/SOLUTION.md) works without an alphabet-specific index but builds two lists. |

[Back to Valid Anagram](../PROBLEM.md)
