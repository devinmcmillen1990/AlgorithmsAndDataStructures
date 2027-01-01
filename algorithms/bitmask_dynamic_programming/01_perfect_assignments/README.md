[Back to Bitmask Dynamic Programming](../README.md)

# Count Perfect Assignments

## Problem

There are n people and n projects, with n at most 20. Entry (i, j) of a square binary matrix says whether person i can take project j. Count the bijections that use only allowed pairs. The empty assignment counts once.

## Examples

```text
assignments([[1, 1], [1, 1]])  →  2
assignments([[0, 1], [0, 1]])  →  0
```

## Solution

Let the mask record assigned projects. Its population count identifies the next person, so their index needs no extra table dimension. Extend each reachable mask by an allowed unused project. Each completed matching has exactly one construction in person order.

### First example, step by step

```text
assigned    ways    transitions
00            1     person 0 can take either project
01            1     person 1 must take project 1
10            1     person 1 must take project 0
11            2     both orders arrive here
```

**Complexity.** O(n · 2ⁿ) time and O(2ⁿ) space for the count table.

## Python solution

[View the source](./perfect_assignments.py) · [Shared implementation](../bitmask_dynamic_programming.py)

```python
from algorithms.bitmask_dynamic_programming.bitmask_dynamic_programming import members


def assignments(allowed: list[list[int]]) -> int:
    n = len(allowed)
    if any(len(row) != n for row in allowed):
        raise ValueError("Expected a square matrix")
    options = [sum(1 << j for j, ok in enumerate(row) if ok) for row in allowed]
    dp = [0] * (1 << n)
    dp[0] = 1
    for mask in range(len(dp) - 1):
        if dp[mask]:
            person = mask.bit_count()
            for project in members(options[person] & ~mask):
                dp[mask | (1 << project)] += dp[mask]
    return dp[-1]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/bitmask_dynamic_programming/tests.py TestBitmaskDynamicProgramming.test_perfect_assignments
```
