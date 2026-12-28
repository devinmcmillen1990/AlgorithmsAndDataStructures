[Two Pointers](../../README.md) / [Valid Palindrome](../PROBLEM.md)

# Valid Palindrome - Two Pointers in Constant Space

Start at opposite ends of `s`. If the left character is punctuation or whitespace, move `left` one position to the right. If the right character is punctuation or whitespace, move `right` one position to the left. After either skip, recheck the loop condition.

Once both characters are letters or digits, compare them in lowercase. A mismatch ends the search. A match lets both pointers move inward. When they meet or cross, all mirrored pairs have matched.

```python
class OptimalTwoPointerSolution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
```

For an input of length `n`, every iteration narrows the remaining interval by at least one character. The worst case takes `O(n)` time. The indices and current characters use `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why use `continue` after skipping a character? | The next character might also need skipping. Restarting the loop checks that the pointers are still apart before reading another pair. |
| What if all the characters are spaces or punctuation? | The pointers meet without a mismatch. The result is `True`, just as it is for an empty cleaned string. |
| Why lowercase only the current pair? | Calling `s.lower()` on the entire input can allocate a new string. Comparing one pair at a time avoids the copies used by the [string reversal check](../c_string_reversal_check/SOLUTION.md). |
| When can this reject an input sooner than cleaning first? | If the first and last letters differ, the scan can stop immediately. [Cleaning first](../b_clean_then_left_right_pointers/SOLUTION.md) reads the entire input before comparing the ends. |

[Back to Valid Palindrome](../PROBLEM.md)
