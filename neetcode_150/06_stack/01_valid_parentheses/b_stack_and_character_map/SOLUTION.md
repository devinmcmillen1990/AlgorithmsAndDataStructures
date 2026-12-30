[Stack](../../README.md) / [Valid Parentheses](../PROBLEM.md)

# Valid Parentheses - Stack and Character Map

After each character, the stack holds the opening brackets that still need a match. The most recent opener is on top because it must close first.

`CHAR_MAP` maps each closing bracket to the opener it needs. Push an opening bracket onto the stack. For a closing bracket, return `False` if the stack is empty or if the opener popped from the top has the wrong type. At the end, an empty stack means every opener found its partner.

## Worked Example

For `s = "([{}])"`, the rightmost character in the stack column is the top.

| Character | Stack after processing | Notes |
| --- | --- | --- |
| `(` | `(` | Push the first opener. |
| `[` | `([` | The square brackets must close before the round ones. |
| `{` | `([{` | The brace is now the most recent opener. |
| `}` | `([` | Pop `{`, which matches `}`. |
| `]` | `(` | Pop `[`, which matches `]`. |
| `)` | Empty | Pop `(`. The input is finished, so return `True`. |

For `s = "[(])"`, the first two characters leave `(` on top of `[`. The next character is `]`, which requires `[`. Popping `(` reveals the mismatch immediately.

## Python Solution

```python
CHAR_MAP = {")": "(", "]": "[", "}": "{"}


class StackAndCharacterMapSolution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char not in CHAR_MAP:
                stack.append(char)
            elif not stack or stack.pop() != CHAR_MAP[char]:
                return False
        return not stack
```

For a string of length `n`, the scan takes `O(n)` time. Each character causes at most one push or pop. The three-entry map takes constant space. The stack uses `O(n)` extra space in the worst case, when every character is an opener.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why do separate counts for each bracket type fail? | In `"[(])"`, each type has equal counts, but the square brackets close before the inner round brackets. Counts lose the nesting order. |
| What prevents a pop from an empty stack? | Python evaluates `not stack` first. If it is true, `or` skips the call to `pop()`. |
| Can we process the string in chunks? | Yes. Keep the stack between chunks. Reject mismatches immediately and check for leftover openers only after the final chunk. |
| Why does this handle deep nesting efficiently? | Each pair needs one push and one pop. [Repeated string replacement](../a_brute_force_string_replacement/SOLUTION.md) can scan the string once per nesting level. |

[Back to Valid Parentheses](../PROBLEM.md)
