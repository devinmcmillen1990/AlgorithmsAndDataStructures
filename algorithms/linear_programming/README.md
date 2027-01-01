[Back to Algorithms](../README.md)

# Linear Programming

A linear program chooses quantities that maximize a weighted sum while respecting linear limits. These exercises allow fractional quantities. The shared primal simplex solver handles max c·x subject to Ax ≤ b and x ≥ 0, with integer coefficients and b ≥ 0. This restriction gives a feasible starting point at zero. It does not solve arbitrary infeasible starts or integer programs.

## Worked example

```text
maximize    3x + 2y
limits      x + y ≤ 4,  x ≤ 2,  y ≤ 3,  x,y ≥ 0

(x, y)      unused capacities      value
(0, 0)      4, 2, 3                   0
(2, 0)      2, 0, 3                   6
(2, 2)      0, 0, 1                  10
```

Add one slack variable per constraint to represent unused capacity. At each pivot, an improving column enters the basis. The smallest allowable ratio of remaining capacity to positive consumption identifies the leaving variable. For example x can increase by at most min(4, 2) = 2 on the first pivot. After rescaling the pivot row, eliminate its column from the other rows, including the objective. Bland’s rule chooses the smallest eligible variable indices to avoid cycling. An improving direction with no limiting row means the objective is unbounded. Each pivot costs O((m + 1)(n + m + 1)) rational operations for m constraints and n variables. The number of pivots can be exponential.

[Step through an example](../explorer.html#linear_programming) in a browser from a local copy. The [shared Python implementation](./linear_programming.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Best Production Mix](./01_production_mix/README.md) | Use one decision variable per product and one inequality per resource |
| [Fractional Edge Packing](./02_fractional_matching/README.md) | Make each edge a variable that consumes capacity at both endpoints |
| [Fair Broadcast](./03_fair_broadcast/README.md) | Introduce a variable t for the minimum coverage |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/linear_programming/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/linear_programming/03_fair_broadcast/fair_broadcast.py
```
