[Back to Trees](../README.md)

# Invert Binary Tree

[View this problem on NeetCode](https://neetcode.io/problems/invert-a-binary-tree/question?list=neetcode150)

**Topics** Binary Tree, Depth-First Search, Breadth-First Search

Given the root of a binary tree, swap the left and right children of every node and return the root of the mirrored tree. In Python, `root` is a [TreeNode](../../models/binary_tree_node.py) or `None` for an empty tree.

The examples list nodes in level order. Each existing node has a left and a right child slot. A `null` marks a missing child and has no child slots of its own. Trailing `null` entries are omitted.

## Examples

```text
Input: root = [1, 2, 3, 4, 5, 6, 7]
Output: [1, 3, 2, 7, 6, 5, 4]

Input: root = [3, 2, 1]
Output: [3, 1, 2]

Input: root = []
Output: []

Input: root = [1, 2, 3, null, 4]
Output: [1, 3, 2, null, null, 4]
```

In the last example, node 2 moves from the left of node 1 to the right. Node 4 moves from the right of node 2 to the left. The two `null` entries in the output are the missing children of node 3.

## Constraints

- The tree contains between 0 and 100 nodes, inclusive.
- `-100 <= Node.val <= 100`

## Solutions

- [Recursive Helper Function](./a_recursive_helper_function/SOLUTION.md)
- [Direct Recursion](./b_recursive/SOLUTION.md)

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test both solutions.

```shell
python 07_trees/01_invert_binary_tree/tests.py
```

Each solution runs every case in [`test_cases.json`](./test_cases.json) and two 100-node chains, one leaning left and one leaning right. Both solutions invert the tree in place, so the tests check the returned root, each node's child references, and the resulting level-order values.
