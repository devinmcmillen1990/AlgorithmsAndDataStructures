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
