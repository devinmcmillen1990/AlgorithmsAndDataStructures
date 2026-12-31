"""Collect unittest suites from problem folders, including numbered directories."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def load_tests(loader, tests, pattern):
    for section in ("algorithms", "neetcode_150", "problems"):
        for path in sorted((ROOT / section).rglob("tests.py")):
            # The matrix suite already loads its numbered examples.
            if path.match("algorithms/matrix_exponentiation/*/tests.py"):
                continue
            module = ".".join(path.relative_to(ROOT).with_suffix("").parts)
            tests.addTests(loader.loadTestsFromName(module))
    return tests


if __name__ == "__main__":
    unittest.main()
