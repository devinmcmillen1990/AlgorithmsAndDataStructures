[Linked List](../../README.md) / [Reverse Linked List](../PROBLEM.md)

# Reverse Linked List - Recursive Stack

Reverse the rest of the list first, then attach the nodes saved by the current call. An empty list or a single node is already reversed, so it can return immediately.

Set aside the first two nodes, `head` and `second`, and call `self.reverseList(rest)`. When the call returns, reverse the saved pair to form `second -> head -> None`. If there was no remainder, return `second`.

Otherwise, `new_head` points to the front of the reversed remainder. The node named `rest` used to be its first node and is now its tail. Set `rest.next = second` to attach the pair, then return `new_head`.

## Worked Example

For `0 -> 1 -> 2 -> 3 -> None`, the calls start with node 0, then node 2, then `None`. The rows below show what happens as the calls **return**, starting with the base case.

| Input to the call | Result returned | Notes |
| --- | --- | --- |
| `None` | `None` | There are no nodes left to reverse. |
| `2 -> 3` | `3 -> 2` | Reverse the pair. With no remainder, node 3 becomes the new head. |
| `0 -> 1 -> 2 -> 3` | `3 -> 2 -> 1 -> 0` | Node 2 is now the tail of `3 -> 2`. Set its `next` to node 1, followed by node 0. |

The entire reversed list ends at the original head, node 0. Its `next` is `None`.

## Python Solution

```python
from typing import Optional

from neetcode_150.models.list_node import ListNode


class RecursiveStackSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        # Set aside two nodes per call to halve the recursion depth.
        second = head.next
        rest = second.next
        new_head = self.reverseList(rest)

        head.next = None
        second.next = head
        if rest is None:
            return second

        # The original head of the remaining list is now its tail.
        rest.next = second
        return new_head
```

Each call does a constant amount of work, so the solution takes `O(n)` time and uses `O(n)` extra space on the call stack. Processing two nodes per call limits a 1,000-node input to 501 calls including the base case. A one-node-per-call version can reach Python's recursion limit on this input.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| What happens when the length is odd? | The final recursive call receives a single node. It returns that node, which becomes the head of the whole reversed list. |
| Why attach the pair to `rest`? | The reversed remainder starts at `new_head` and ends at `rest`. Appending to its tail preserves every link already reversed. |
| Where are the waiting pairs stored? | Each call retains its local references. The [explicit stack solution](../a_brute_force_stack/SOLUTION.md) stores its pending nodes in a Python list. |
| How does this differ from tail recursion? | This solution relinks nodes after the recursive call returns. The [tail-recursive solution](../d_tail_recursion/SOLUTION.md) changes the links before making the next call. |

[Back to Reverse Linked List](../PROBLEM.md)
