[Back to Bitmask Dynamic Programming](../README.md)

# Freight Elevator

## Problem

A warehouse needs to move at most 18 crates of positive integer weight. A trip has a fixed positive capacity. Crates can be reordered but cannot be split. Return the fewest trips, or −1 if a crate cannot fit.

## Examples

```text
trips([4, 8, 6, 2], 10)  →  2
trips([7, 7, 7], 12)  →  3
```

## Solution

For each subset keep the smallest pair (trips, load of last trip) in lexicographic order. Trying every possible last crate covers every loading order. For the same trip count a lighter last trip leaves at least as much space for the next crate. Even a full final trip can require only one new trip to add any feasible crate.

### First example, step by step

```text
one optimal packing    load     open space
trip 1                 4 + 6        0
trip 2                 8 + 2        0

Total weight 20 ÷ capacity 10 = at least 2 trips. This packing attains it.
```

**Complexity.** O(n · 2ⁿ) time and O(2ⁿ) extra space.

## Python solution

[View the source](./freight_elevator.py) · [Shared implementation](../bitmask_dynamic_programming.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.bitmask_dynamic_programming.bitmask_dynamic_programming import members


def trips(weights: list[int], capacity: int) -> int:
    if capacity <= 0 or any(w <= 0 for w in weights):
        raise ValueError("Weights and capacity must be positive")
    if any(w > capacity for w in weights):
        return -1
    n = len(weights)
    best = [(n + 1, 0)] * (1 << n)
    best[0] = (0, 0)
    for mask in range(1, len(best)):
        for i in members(mask):
            rides, load = best[mask ^ (1 << i)]
            if rides and load + weights[i] <= capacity:
                candidate = (rides, load + weights[i])
            else:
                candidate = (rides + 1, weights[i])
            best[mask] = min(best[mask], candidate)
    return best[-1][0]


def main() -> None:
    print(trips([4, 8, 6, 2], 10))
    print(trips([7, 7, 7], 12))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/bitmask_dynamic_programming/tests.py TestBitmaskDynamicProgramming.test_freight_elevator
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/bitmask_dynamic_programming/03_freight_elevator/freight_elevator.py
```

```text
2
3
```
