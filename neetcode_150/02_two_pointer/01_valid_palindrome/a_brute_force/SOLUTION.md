[Two Pointers](../../README.md) / [Valid Palindrome](../PROBLEM.md)

# Valid Palindrome - Brute Force

Keep the letters and digits in `s` and convert letters to lowercase. Build the reverse by placing each character at the front of a second string. The original input is a valid palindrome if the two cleaned sequences match.

For example, `Tab a cat` becomes `tabacat`. Its reverse is `tacabat`, so the comparison returns `False`.

```python
class BruteForceSolution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = ''
        for char in s:
            if char.isalnum():
                clean_string += char.lower()
        reversed_string = ''
        for char in clean_string:
            reversed_string = char + reversed_string
        return clean_string == reversed_string
```

For an input of length `n`, repeatedly prepending to an immutable string can copy up to `1 + 2 + ... + n` characters. This gives `O(n^2)` worst-case time. The cleaned and reversed strings use `O(n)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why keep digits? | Digits are alphanumeric. Dropping the 0 in `0P` would turn a mismatch into a single matching character. |
| What if the input contains only punctuation? | Both strings are empty, so the comparison returns `True`. |
| Can you build the reverse in linear time? | Yes. [Join the cleaned characters and reverse with a slice](../c_string_reversal_check/SOLUTION.md). This avoids copying the growing reverse at each step. |
| Can you skip building the reverse? | Yes. [Compare the cleaned characters from opposite ends](../b_clean_then_left_right_pointers/SOLUTION.md) and stop at the first mismatch. |

[Back to Valid Palindrome](../PROBLEM.md)
