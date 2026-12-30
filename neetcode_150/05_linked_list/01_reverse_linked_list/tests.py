import sys
import unittest
from importlib import import_module
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from neetcode_150.models.list_node import ListNode
from utils.load_test_cases import load_test_cases


class TestReverseLinkedList(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_reversal(self, solution, values, expected) -> None:
        nodes = [ListNode(value) for value in values]
        for node, successor in zip(nodes, nodes[1:]):
            node.next = successor

        head = nodes[0] if nodes else None
        current = solution.reverseList(head)

        # Check identities even for equal values. A bounded walk cannot loop on a cycle.
        actual = []
        for index, node in enumerate(reversed(nodes)):
            self.assertIs(current, node, f"Wrong node at output index {index}")
            actual.append(current.val)
            current = current.next
        self.assertIsNone(current, "The reversed tail must point to None")
        self.assertEqual(actual, expected)

    def _check_cases(self, solution) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"], values=case["input"]):
                self._check_reversal(solution, case["input"], case["expected"])

        # Exercise both odd and even lengths near the recursion limit.
        for length in (999, 1000):
            with self.subTest(length=length):
                values = list(range(length))
                self._check_reversal(solution, values, values[::-1])

    def test_brute_force_stack(self) -> None:
        module = import_module(".a_brute_force_stack.brute_force_stack", PROBLEM_PACKAGE)
        self._check_cases(module.BruteForceStackSolution())

    def test_iterative_three_pointers(self) -> None:
        module = import_module(
            ".b_iterative_three_pointers.iterative_three_pointers_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.IterativeThreePointerSolution())

    def test_recursive_stack(self) -> None:
        module = import_module(".c_recursive_stack.recursive_stack_solution", PROBLEM_PACKAGE)
        self._check_cases(module.RecursiveStackSolution())

    def test_tail_recursion(self) -> None:
        module = import_module(".d_tail_recursion.tail_recursion_solution", PROBLEM_PACKAGE)
        self._check_cases(module.TailRecursionSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
