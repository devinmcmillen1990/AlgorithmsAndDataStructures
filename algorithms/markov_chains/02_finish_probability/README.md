[Back to Markov Chains](../README.md)

# Reach the Goal First

## Problem

Two distinct states mean success and failure. Return the exact probability of hitting success before failure from the given start. Stop on first arrival, even if the input includes outgoing transitions there. Every state must be able to reach a stop.

## Examples

```text
chance([[1, 1, 0], [0, 0, 0], [0, 1, 1]], 1, 2, 0)  →  Fraction(1, 2)
chance([[1, 0], [0, 1]], 0, 0, 1)  →  Fraction(1)
```

## Solution

Give success value 1 and failure value 0. Each remaining value is the weighted average of the next states. In the first example, starting at state 1 leads to 0 or 2 with equal probability. There is no extra reward per step.

### First example, step by step

```text
state 0   failure    P(0) = 0
state 2   success    P(2) = 1
state 1   undecided  P(1) = ½·P(0) + ½·P(2) = ½
```

**Complexity.** For n states, O(n³) rational operations and O(n²) storage. Fraction sizes affect the actual cost.

## Python solution

[View the source](./finish_probability.py) · [Shared implementation](../markov_chains.py)

```python
from fractions import Fraction

from algorithms.markov_chains.markov_chains import Weights, first_step


def chance(weights: Weights, start: int, goal: int, failure: int) -> Fraction:
    if goal == failure or not 0 <= start < len(weights):
        raise ValueError("Invalid start or indistinguishable outcomes")
    return first_step(weights, {goal: 1, failure: 0}, reward=0)[start]
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/markov_chains/tests.py TestMarkovChains.test_finish_probability
```
