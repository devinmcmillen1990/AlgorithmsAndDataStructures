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
