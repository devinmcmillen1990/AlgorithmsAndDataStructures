[Linked List](../../README.md) / [Reverse Linked List](../PROBLEM.md)

# Reverse Linked List - Tail Recursion

The helper `reverse(current, previous)` receives the unprocessed part of the list and the part already reversed. It saves the next node, turns the current link around, and advances both references. Once `current` is `None`, the reversed list starts at `previous`.

The recursive call is the final action. Each caller returns the result directly, with no links left to change. This is what makes the function **tail-recursive**. Processing up to two nodes per call keeps the recursion depth lower for long inputs.

## Worked Example

For `0 -> 1 -> 2 -> 3 -> None`, the table shows the arguments at the **start** of each helper call.

| Call | Remaining list from `current` | Reversed list from `previous` | Notes |
| --- | --- | --- | --- |
| First | `0 -> 1 -> 2 -> 3` | `None` | Reverse node 0, then node 1. Pass nodes 2 and 1 to the next call. |
| Second | `2 -> 3` | `1 -> 0` | Reverse node 2, then node 3. Pass `None` and node 3 to the next call. |
| Third | `None` | `3 -> 2 -> 1 -> 0` | Return node 3. Each waiting call passes the same result back. |

## Python Solution

```python
from typing import Optional

from neetcode_150.models.list_node import ListNode


class TailRecursionSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse(
            current: Optional[ListNode], previous: Optional[ListNode]
        ) -> Optional[ListNode]:
            # Reverse up to two nodes per call to halve the recursion depth.
            for _ in range(2):
                if current is None:
                    return previous
                next_node = current.next
                current.next = previous
                previous = current
                current = next_node
            return reverse(current, previous)

        return reverse(head, None)
```

Reversing `n` nodes takes `O(n)` time. Python retains each call frame, even for a tail call, so the stack uses `O(n)` extra space. At 1,000 nodes, the helper makes 501 calls including the base case.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why check for `None` inside the loop? | With an odd number of nodes, the final call can run out of nodes after just one iteration. The check also handles an empty input. |
| Why return `previous`? | At the base case, `current` is empty and `previous` points to the entire reversed list. For an empty input, both are `None`. |
| When do the links change? | Each call reverses its links before calling the helper again. The [recursive stack solution](../c_recursive_stack/SOLUTION.md) makes those changes while its calls return. |
| Can we keep the same logic and avoid recursive calls? | Yes. The [iterative three-pointer solution](../b_iterative_three_pointers/SOLUTION.md) carries the same references through a loop and uses `O(1)` extra space. |

[Back to Reverse Linked List](../PROBLEM.md)
