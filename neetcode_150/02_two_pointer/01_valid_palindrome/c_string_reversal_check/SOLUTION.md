[Two Pointers](../../README.md) / [Valid Palindrome](../PROBLEM.md)

# Valid Palindrome - String Reversal Check

Filter out non-alphanumeric characters, lowercase the remaining characters, and join them into one string. The slice `clean_string[::-1]` walks that string backward. Equality with the reverse means every character matches its mirror.

For example, `12:3-21` becomes `12321`, which reads the same in both directions.

```python
class StringReversalCheckSolution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = ''.join(char.lower() for char in s if char.isalnum())
        return clean_string == clean_string[::-1]
```

For an input of length `n`, filtering, joining, reversing, and comparing each take at most `O(n)` time. The total is `O(n)` time and `O(n)` extra space for the cleaned string, its reverse, and temporary storage used by `join`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| What does `[::-1]` mean? | The slice has a step of `-1`. With both endpoints omitted, it visits every character from last to first. |
| Why clean the string before comparing? | A direct comparison of `A!a` and `a!A` would fail. Filtering and lowercasing give `aa` in both directions. |
| Why is slicing faster than repeatedly prepending characters? | Slicing builds the reverse in one pass. [Repeated concatenation](../a_brute_force/SOLUTION.md) copies the characters accumulated so far on each step. |
| Can the comparison run in constant extra space? | Yes. [Two pointers on the original string](../d_optimal_two_pointer/SOLUTION.md) compare only the current pair and skip non-alphanumeric characters. |

[Back to Valid Palindrome](../PROBLEM.md)
