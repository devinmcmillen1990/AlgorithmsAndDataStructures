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
