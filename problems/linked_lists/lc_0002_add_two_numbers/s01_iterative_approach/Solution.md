# 1. Iterative Approach

[Back to Problem](../AddTwoNumbers.md)

## Idea

Start with a dummy node, `output`, and use `current` to track the end of the result. Keep adding digits while either list has a node left or there is a carry. The [recursive approach](../s02_recursive_approach/Solution.md) passes the carry to the next call.

Each iteration starts with `total = carry`. For each list that still has a node, add its digit to `total` and advance to the next node.

Append a node containing `total % 10`, move `current` to that node, and save `total // 10` for the next iteration. Return `output.next` to skip the dummy node.

## Code

```python
class Solution:
    def addTwoNumbers(self, l1: ListNode|None, l2: ListNode|None) -> ListNode|None:
        output = ListNode(0)                # Place holder ListNode(0)
        current = output
        carry = 0                           # manages the carry for each iteration if the total>=10
        while l1 is not None or l2 is not None or carry != 0:
            total = carry                   # basically -> total=0 (start each iteration) then total+=carry (add the carry)
            if l1 is not None:
                total += l1.val             # (+l1)total
                l1 = l1.next                # move l1
            if l2 is not None:
                total += l2.val             # (+l2)total
                l2 = l2.next                # move l2
            carry = total // 10             # get the carry over from the total if total>=10
            digit = total % 10              # mod10 the total to get the remainder
            current.next = ListNode(digit)  # assign to the next node
            current = current.next          # move current
        return output.next                  # return output.next because the first node is a placeholder
```

## Time Complexity

<strong>O(m+n)</strong>, where "m" is the length of "l1" and "n" is the length of "l2"

## Space Complexity

<strong>O(n)</strong>, where "n" is the length of the longest linked list

## Categories
- Singly Linked List
- Iteration

[Back to Problem](../AddTwoNumbers.md)
