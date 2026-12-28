[Two Pointers](../../README.md) / [Valid Palindrome](../PROBLEM.md)

# Valid Palindrome - Clean Then Use Two Pointers

Collect the lowercase letters and digits in a list. Place `left` at the first character and `right` at the last. If the two characters differ, return `False`. Otherwise, move both pointers inward.

When the pointers meet or cross, every mirrored pair has matched. A single middle character always matches itself.

```python
class CleanThenLeftRightPointerSolution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = []
        for char in s:
            if char.isalnum():
                clean_string.append(char.lower())
        left, right = 0, len(clean_string) - 1
        while left < right:
            if clean_string[left] != clean_string[right]:
                return False
            left += 1
            right -= 1
        return True
```

For an input of length `n`, filtering takes `O(n)` time and the loop compares at most `n // 2` pairs. Overall, the solution takes `O(n)` time and `O(n)` extra space for the cleaned list.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why start `right` at `len(clean_string) - 1`? | A list of length `m` ends at index `m - 1`. If the list is empty, `right` is `-1` and the loop never indexes it. |
| Can this stop at the first mismatch? | Yes, after filtering. For `ab`, the first comparison fails. The [brute-force solution](../a_brute_force/SOLUTION.md) builds the full reverse before comparing. |
| What happens with an odd number of letters or digits? | For `Radar`, the pointers compare `r` with `r` and `a` with `a`, then meet at `d`. No further comparison is needed. |
| Can you avoid storing the list? | Yes. [Move pointers over the original string](../d_optimal_two_pointer/SOLUTION.md) and skip punctuation and spaces as you encounter them. |

[Back to Valid Palindrome](../PROBLEM.md)
