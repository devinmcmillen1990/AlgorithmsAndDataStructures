[Stack](../../README.md) / [Valid Parentheses](../PROBLEM.md)

# Valid Parentheses - Brute Force String Replacement

Every nonempty valid string has an innermost pair, such as `()`, `[]`, or `{}`, with nothing between the two brackets. Removing that pair leaves the surrounding brackets in the same order. For example, removing `[]` from `"([])"` exposes `()`.

Each pass removes adjacent pairs of each type in turn. If the string becomes empty, every bracket had a matching partner. If a pass leaves a nonempty string unchanged, there is no innermost pair left to remove, so the string is invalid.

## Worked Example

For `s = "([{}])"`, each call to `replace` uses the result of the previous call. The columns follow the order in the code.

| Pass | Start | After removing `()` | After removing `[]` | After removing `{}` | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | `([{}])` | `([{}])` | `([{}])` | `([])` | Removing the braces exposes the square brackets. |
| 2 | `([])` | `([])` | `()` | `()` | The check for round brackets has already run in this pass. |
| 3 | `()` | `""` | `""` | `""` | The string is empty, so return `True`. |

For `s = "[(])"`, the first pass removes nothing. Since `shorter == s`, the method returns `False`.

## Python Solution

```python
class BruteForceStringReplacementSolution:
    def isValid(self, s: str) -> bool:
        while s:
            shorter = s.replace("()", "").replace("[]", "").replace("{}", "")
            if shorter == s:
                return False
            s = shorter
        return True
```

For a string of length `n`, the worst-case time is `O(n^2)`. With deeply nested round brackets, each pass removes just one pair and scans the remaining string. Peak extra space is `O(n)` because only a few strings are live at once. Earlier intermediate strings can be discarded.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Can one pass remove several layers? | Yes. In `"[()]"`, removing `()` exposes `[]` before the square-bracket replacement runs. |
| Why check whether the string changed? | Without that check, an input such as `"(]"` would repeat forever. |
| Can an odd-length string be valid? | No. Every pair uses exactly two characters, so an odd length can be rejected immediately. |
| How can we avoid rescanning the string? | The [stack and character map solution](../b_stack_and_character_map/SOLUTION.md) remembers unmatched openers and checks each closer in one pass. |

[Back to Valid Parentheses](../PROBLEM.md)
