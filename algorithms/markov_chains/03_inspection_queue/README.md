[Back to Markov Chains](../README.md)

# Inspection Queue

## Problem

An item spends one minute per inspection. After each minute it may be routed to another station, sent back to the current station or released. Given integer transition weights and one release state, return the exact expected minutes from the chosen start. All stations must have a path to release.

## Examples

```text
minutes([[1, 0], [1, 1]], 0, 1)  →  Fraction(2)
minutes([[0, 0, 0], [1, 2, 0], [0, 1, 1]], 0, 2)  →  Fraction(4)
```

## Solution

Charge one minute for each transition before release. The first example has a one-half chance of repeating the same inspection. In the second example the first station always forwards the item and the next releases it with probability one third per minute. The mean is 1 + 3 = 4.

### First example, step by step

```text
released      E(1) = 0
inspecting    E(0) = 1 + ½·E(0) + ½·E(1)
              ½·E(0) = 1
              E(0) = 2 minutes
```

**Complexity.** O(n³) rational operations and O(n²) storage for n states.

## Python solution

[View the source](./inspection_queue.py) · [Shared implementation](../markov_chains.py)

```python
import sys
from fractions import Fraction
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.markov_chains.markov_chains import Weights, first_step


def minutes(weights: Weights, start: int, release: int) -> Fraction:
    if not 0 <= start < len(weights):
        raise ValueError("Unknown start state")
    return first_step(weights, {release: 0}, reward=1)[start]


def main() -> None:
    print(minutes([[1, 0], [1, 1]], 0, 1))
    print(minutes([[0, 0, 0], [1, 2, 0], [0, 1, 1]], 0, 2))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/markov_chains/tests.py TestMarkovChains.test_inspection_queue
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/markov_chains/03_inspection_queue/inspection_queue.py
```

```text
2
4
```
