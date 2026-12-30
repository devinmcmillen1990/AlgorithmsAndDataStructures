[Linked List](../../README.md) / [Reverse Linked List](../PROBLEM.md)

# Reverse Linked List - Iterative Three Pointers

Split the list into a reversed prefix and an unprocessed suffix. At the start of each iteration, `previous` points to the first node of the reversed prefix and `current` points to the next node to process.

Save `current.next` in `next_node` before changing the link. Point `current.next` back to `previous`, then move `previous` to `current` and `current` to `next_node`. When `current` reaches `None`, `previous` points to the new head.

## Worked Example

Start with `0 -> 1 -> 2 -> 3 -> None`. Each step moves one node from the front of the remaining list to the front of the reversed list.

| Step | Reversed list from `previous` | Remaining list from `current` | Notes |
| --- | --- | --- | --- |
| Start | `None` | `0 -> 1 -> 2 -> 3` | No links have changed yet. |
| Reverse 0 | `0` | `1 -> 2 -> 3` | Node 0 points to `None` and becomes the tail. |
| Reverse 1 | `1 -> 0` | `2 -> 3` | Save node 2 before redirecting node 1. |
| Reverse 2 | `2 -> 1 -> 0` | `3` | Node 3 is the last unprocessed node. |
| Reverse 3 | `3 -> 2 -> 1 -> 0` | `None` | Return `previous`, which points to node 3. |

## Python Solution

```python
from typing import Optional

from neetcode_150.models.list_node import ListNode


class IterativeThreePointerSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        previous = None
        current = head
        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous
```

The loop visits each of the `n` nodes once, taking `O(n)` time. It keeps only a fixed number of node references, so it uses `O(1)` extra space.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why save `next_node` first? | After `current.next = previous`, following `current.next` takes you backward. The saved reference is how you reach the untouched part of the list. |
| What happens with an empty list or a single node? | An empty list skips the loop and returns `None`. A single node goes through the loop once and becomes both head and tail. |
| How does this save space compared with an explicit stack? | The [stack solution](../a_brute_force_stack/SOLUTION.md) remembers every node. Here the reversed links themselves preserve the order of the processed nodes. |
| Can the same pointer updates be written recursively? | Yes. [Tail recursion](../d_tail_recursion/SOLUTION.md) passes `current` and `previous` to the next call. Python keeps those calls on the stack. |

[Back to Reverse Linked List](../PROBLEM.md)
