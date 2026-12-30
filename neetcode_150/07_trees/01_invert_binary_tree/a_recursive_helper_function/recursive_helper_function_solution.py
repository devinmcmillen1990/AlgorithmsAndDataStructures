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
