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
        