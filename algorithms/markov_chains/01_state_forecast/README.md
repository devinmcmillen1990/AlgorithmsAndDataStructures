[Back to Markov Chains](../README.md)

# State Forecast

## Problem

Given a square matrix of nonnegative integer transition weights, a starting state and a nonnegative step count, return the probability of each final state. Every source column must have positive total weight. Allow small floating-point rounding differences.

## Examples

```text
forecast([[1, 0], [1, 1]], 0, 2)  →  [0.25, 0.75]
forecast([[0, 1], [1, 0]], 1, 0)  →  [0.0, 1.0]
```

## Solution

Use matrix exponentiation to jump to the requested step. The starting distribution contains a single one, so multiplying by it selects exactly the starting column of the powered matrix. At step zero that matrix is the identity.

### First example, step by step

```text
step    state 0    state 1    total
  0       1          0          1
  1       1/2        1/2        1
  2       1/4        3/4        1

The first source column [1, 1] becomes [1/2, 1/2] after normalization.
```

**Complexity.** For n states and t moves, O(n³ log(t + 1) + n²) arithmetic operations and O(n²) space.

## Python solution

[View the source](./state_forecast.py) · [Shared implementation](../markov_chains.py)

```python
from algorithms.markov_chains.markov_chains import Weights, probabilities
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power


def forecast(weights: Weights, start: int, steps: int) -> list[float]:
    if not 0 <= start < len(weights):
        raise ValueError("Unknown start state")
    transition = [[float(x) for x in row] for row in probabilities(weights)]
    future = matrix_power(transition, steps)
    return [float(row[start]) for row in future]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/markov_chains/tests.py TestMarkovChains.test_state_forecast
```
