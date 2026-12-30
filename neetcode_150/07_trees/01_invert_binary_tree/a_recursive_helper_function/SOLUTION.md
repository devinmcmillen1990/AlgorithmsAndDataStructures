[Trees](../../README.md) / [Invert Binary Tree](../PROBLEM.md)

# Invert Binary Tree - Recursive Helper Function

The helper `invert(node)` mirrors the subtree rooted at `node` and returns that same node. An empty subtree is already inverted, so `invert(None)` returns `None`.

At each node, the original right subtree belongs on the left, and the original left subtree belongs on the right. The helper first mirrors each of those subtrees. Python evaluates both calls on the right side of the assignment before changing either child reference. Once the two results trade places, the entire subtree is mirrored.

## Worked Example

For `root = [1, 2, 3, 4, 5, 6, 7]`, the helper visits the right subtree first. The diagram shows the result after every call has returned.

```text
    Before               After

       1                   1
     /   \               /   \
    2     3             3     2
   / \   / \           / \   / \
  4   5 6   7         7   6 5   4
```

The rows follow the order in which calls on real nodes return. Each number identifies a node.

| Returning node | New left child | New right child | Notes |
| --- | --- | --- | --- |
| 7, then 6 | `None` | `None` | Both are leaves, so their child references stay empty. |
| 3 | 7 | 6 | The original right child, 7, is now on the left. |
| 5, then 4 | `None` | `None` | Both leaves return unchanged. |
| 2 | 5 | 4 | The subtree rooted at 2 is now mirrored. |
| 1 | 3 | 2 | Attach both mirrored subtrees on opposite sides. |

The result in level order is `[1, 3, 2, 7, 6, 5, 4]`.

## Python Solution

```python
from typing import Optional

from neetcode_150.models.binary_tree_node import TreeNode


class RecursiveHelperFunctionSolution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def invert(node: Optional[TreeNode]) -> Optional[TreeNode]:
            if node is None:
                return None
            node.left, node.right = invert(node.right), invert(node.left)
            return node

        return invert(root)
```

The helper visits each of the `n` nodes once, taking `O(n)` time. It reuses the nodes and takes `O(h)` extra space on the call stack, where `h` is the number of nodes on the longest root-to-leaf path. A balanced tree uses `O(log n)` stack space, while a chain uses `O(n)`.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why return the node after swapping its children? | The parent uses that return value to attach the mirrored subtree. The outermost call returns the root of the entire tree. |
| What happens if a node has only a right child? | The mirrored right subtree becomes its left child. The call on the missing left child returns `None` for the new right side. |
| Can we swap the children before the recursive calls? | Yes. Swap first, then visit both children in their new positions exactly once. |
| Is a separate helper necessary? | No. The [direct recursion solution](../b_recursive/SOLUTION.md) calls `self.invertTree` on each child and saves the results in local variables. |

[Back to Invert Binary Tree](../PROBLEM.md)
