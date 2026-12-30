[Back to Linked List](../README.md)

# Reverse Linked List

[View this problem on NeetCode](https://neetcode.io/problems/reverse-a-linked-list/question?list=neetcode150)

**Topics** Linked List, Recursion

Given the head of a singly linked list, reverse the order of its nodes and return the new head. The original last node becomes the new head. The original first node becomes the tail and points to `None`.

The examples show the node values in traversal order. In Python, `head` is a [ListNode](../../models/list_node.py) or `None` for an empty list.

## Examples

```text
Input: head = [0, 1, 2, 3]
Output: [3, 2, 1, 0]

Input: head = []
Output: []

Input: head = [4, 4, 2, 3, 1]
Output: [1, 3, 2, 4, 4]
```

## Constraints

- The list contains between 0 and 1,000 nodes, inclusive.
- `-1000 <= Node.val <= 1000`

## Solutions

- [Brute Force Stack](./a_brute_force_stack/SOLUTION.md)
- [Iterative Three Pointers](./b_iterative_three_pointers/SOLUTION.md)
- [Recursive Stack](./c_recursive_stack/SOLUTION.md)
- [Tail Recursion](./d_tail_recursion/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test all four solutions.

```shell
python 05_linked_list/01_reverse_linked_list/tests.py
```

Each solution runs every case in [`test_cases.json`](./test_cases.json) plus lists of 999 and 1,000 nodes. The tests verify that the original nodes appear in reverse order with their values intact and that the new tail points to `None`.
