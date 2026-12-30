[Trees](../../README.md) / [Invert Binary Tree](../PROBLEM.md)

# Invert Binary Tree - Direct Recursion

Each call to `invertTree` handles one subtree. If `root` is `None`, the call returns `None`. Otherwise, it mirrors the two child subtrees and attaches them to opposite sides of `root`.

The names `left` and `right` describe where each subtree will go. The first call mirrors `root.right` and saves the result in `left`. The second call still needs the original `root.left`, so the method waits until both calls finish before updating the child references. It then returns the original root.

## Worked Example

For `root = [1, 2, 3, null, 4]`, node 4 starts as the right child of node 2. Mirroring the tree moves node 2 to the right of node 1 and node 4 to the left of node 2.

```text
  Before           After

     1               1
    / \             / \
   2   3           3   2
    \                 /
     4               4
```

The table shows the local variables just before each call on a real node updates its children. The right subtree finishes first.

| Returning node | `left` from the original right | `right` from the original left | Notes |
| --- | --- | --- | --- |
| 3 | `None` | `None` | Both child calls return `None`. |
| 4 | `None` | `None` | This leaf returns to the call for node 2. |
| 2 | 4 | `None` | Node 4 moves to the left. The right side becomes empty. |
| 1 | 3 | 2 | Node 2 brings its newly mirrored subtree with it. |

The result is `[1, 3, 2, null, null, 4]`. The two missing children belong to node 3.

## Python Solution

```python
from typing import Optional

from neetcode_150.models.binary_tree_node import TreeNode


class RecursiveSolution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        left = self.invertTree(root.right)
        right = self.invertTree(root.left)
        root.left = left
        root.right = right
        return root
```

Visiting each of the `n` nodes once takes `O(n)` time. Each active call stores a constant number of references. With `h` nodes on the longest root-to-leaf path, the call stack uses `O(h)` extra space. That is `O(log n)` for a balanced tree and `O(n)` for a chain.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| What goes wrong if we assign to `root.left` immediately? | The next call would receive the subtree that just moved from the right. The original left subtree would be lost. |
| Can we avoid the two local variables? | Yes. The [recursive helper solution](../a_recursive_helper_function/SOLUTION.md) uses a single assignment that evaluates both calls before updating the children. |
| What happens if we invert the tree twice? | Every child moves back to its original side. The tree has the same nodes, values, and connections as before. |
| How could we avoid recursion on a very deep tree? | Use a queue for breadth-first traversal. Swap each node's children and enqueue its nonempty children. The queue uses `O(w)` space, where `w` is the maximum number of nodes on a level. |

[Back to Invert Binary Tree](../PROBLEM.md)
