import sys
import unittest
from importlib import import_module
from pathlib import Path


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.load_test_cases import load_test_cases


class TestNumberOfIslands(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, solution, *, in_place: bool = False) -> None:
        def check(name: str, original: list[list[str]], expected: int) -> None:
            with self.subTest(name=name):
                # Copy each row so sinking land cannot change another solution's input.
                grid = [row.copy() for row in original]
                actual = solution.numIslands(grid)
                self.assertIs(type(actual), int)
                self.assertEqual(actual, expected)
                if in_place:
                    self.assertEqual(grid, [["0"] * len(row) for row in original])
                else:
                    self.assertEqual(grid, original)

        for case in self.cases:
            check(case["name"], case["input"], case["expected"])

        # Generate the largest grids here to keep the snapshots readable.
        check("solid_100_by_100", [["1"] * 100 for _ in range(100)], 1)
        checkerboard = [[str((r + c) % 2) for c in range(100)] for r in range(100)]
        check("checkerboard_100_by_100", checkerboard, 5000)

        # Every other row joins two strips at alternating ends of one long path.
        snake = [["1"] * 100 if r % 2 == 0 else ["0"] * 100 for r in range(100)]
        for r in range(1, 100, 2):
            snake[r][99 if r % 4 == 1 else 0] = "1"
        check("winding_path_100_by_100", snake, 1)

    def test_recursive_dfs(self) -> None:
        module = import_module(".01_recursive_dfs.recursive_dfs_solution", PROBLEM_PACKAGE)
        self._check_cases(module.RecursiveDfsSolution())

    def test_iterative_dfs_stack(self) -> None:
        module = import_module(
            ".02_iterative_dfs_stack.iterative_dfs_stack_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.IterativeDfsSolution())

    def test_bfs(self) -> None:
        module = import_module(".03_bfs.bfs_solution", PROBLEM_PACKAGE)
        self._check_cases(module.BfsSolution())

    def test_in_place_dfs(self) -> None:
        module = import_module(
            ".04_in_place_dfs_memory_optimization.in_place_dfs_memory_optimization_solution",
            PROBLEM_PACKAGE,
        )
        self._check_cases(module.InPlaceDfsMemoryOptimizationSolution(), in_place=True)

    def test_union_find(self) -> None:
        module = import_module(
            ".05_union_find_disjoint_set.union_find_disjoint_set_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.UnionFindDisjointSetSolution())


if __name__ == "__main__":
    unittest.main(verbosity=2)
