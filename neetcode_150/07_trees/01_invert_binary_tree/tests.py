import sys
import unittest
from collections import deque
from importlib import import_module
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from neetcode_150.models.binary_tree_node import TreeNode
from utils.load_test_cases import load_test_cases


def build_tree(values):
    nodes = [TreeNode(value) if value is not None else None for value in values]
    children = iter(nodes)
    root = next(children, None)
    original_links = []

    # Only real parents consume child slots in the level-order input.
    for node in nodes:
        if node is not None:
            node.left = next(children, None)
            node.right = next(children, None)
            original_links.append((node, node.left, node.right))
    return root, original_links


def level_order(root):
    values = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
        else:
            values.append(node.val)
            queue.extend((node.left, node.right))

    while values and values[-1] is None:
        values.pop()
    return values


class TestInvertBinaryTree(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_inversion(self, solution, values, expected) -> None:
        root, original_links = build_tree(values)
        result = solution.invertTree(root)

        # Check identity before traversing, even when several nodes have the same value.
        self.assertIs(result, root)
        for node, left, right in original_links:
            self.assertIs(node.left, right, f"Wrong left child at node {node.val}")
            self.assertIs(node.right, left, f"Wrong right child at node {node.val}")
        self.assertEqual(level_order(result), expected)

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"], root=case["input"]):
                self._check_inversion(solution, case["input"], case["expected"])

        # A chain of 100 nodes reaches the greatest possible recursion depth here.
        left_chain = [0]
        right_chain = [0]
        for value in range(1, 100):
            left_chain.extend((value, None))
            right_chain.extend((None, value))
        left_chain.pop()  # Omit the trailing empty child slot.

        with self.subTest(name="maximum_left_chain"):
            self._check_inversion(solution, left_chain, right_chain)
        with self.subTest(name="maximum_right_chain"):
            self._check_inversion(solution, right_chain, left_chain)

    def test_recursive_helper_function(self) -> None:
        module = import_module(
            ".a_recursive_helper_function.recursive_helper_function_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.RecursiveHelperFunctionSolution())

    def test_recursive(self) -> None:
        module = import_module(".b_recursive.recursive_solution", PROBLEM_PACKAGE)
        self._check_cases(module.RecursiveSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
