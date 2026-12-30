[Linked List](../../README.md) / [Reverse Linked List](../PROBLEM.md)

# Reverse Linked List - Brute Force Stack

Walk from the head to the tail, pushing each node onto a stack. The last node pushed is the first one popped, so it becomes the new head. Each subsequent pop gives the next node in the reversed list.

Once the stack is empty, the original head is the new tail. Set its `next` to `None` to break its old link to the second node.

## Worked Example

For `0 -> 1 -> 2 -> 3 -> None`, the first pass fills the stack with `[0, 1, 2, 3]`. The table shows the nodes by value, with the top of the stack on the right.

| Stack after the step | Action | Notes |
| --- | --- | --- |
| `[0, 1, 2]` | Pop 3 | Save node 3 as `new_head` and `current`. |
| `[0, 1]` | Link `3 -> 2` | Pop node 2 and move `current` to it. |
| `[0]` | Link `2 -> 1` | Replace node 2's old link to node 3. |
| `[]` | Link `1 -> 0` | Node 0 still points to node 1. |
| `[]` | Link `0 -> None` | The list now ends at node 0. Return node 3. |

## Python Solution

```python
from typing import Optional

from neetcode_150.models.list_node import ListNode


class BruteForceStackSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        stack = []
        current = head
        while current:
            stack.append(current)
            current = current.next
        new_head = stack.pop()
        current = new_head
        while stack:
            current.next = stack.pop()
            current = current.next
        current.next = None
        return new_head
```

Each of the `n` nodes is pushed and popped once. The solution takes `O(n)` time and uses `O(n)` extra space for the stack of node references.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why save the nodes themselves? | A reference lets us change a node's `next` link while keeping its value and identity, even when several nodes have the same value. |
| What happens if the list is empty? | The initial check returns `None` before the first `pop()`. |
| How does this compare with recursion? | The [recursive stack solution](../c_recursive_stack/SOLUTION.md) keeps pending nodes in Python's call frames. Both approaches use linear extra space. |
| Can we avoid storing the whole list? | Yes. The [iterative three-pointer solution](../b_iterative_three_pointers/SOLUTION.md) saves the next node before reversing each link and uses constant extra space. |

[Back to Reverse Linked List](../PROBLEM.md)
