[Back to Binary Lifting](../README.md)

# Relay Routes

## Problem

Every relay forwards a message to one fixed relay each second. Cycles and self-loops are allowed. Given the destination of each relay and a batch of (start, seconds) requests, return the final relay for each message. Durations may reach 10¹⁸.

## Examples

```text
route([1, 2, 3, 4, 2], [(0, 5), (2, 3)])  →  [2, 2]
route([1, 2, 0], [(0, 10**18), (1, 0)])  →  [1, 1]
```

## Solution

Precompute jumps through the largest requested duration. The same table works from every starting point. In the first example the two-step and four-step rows already encode the cycle through relays 2, 3 and 4.

### First example, step by step

```text
start     seconds    jumps taken                 finish
  0          5       0 --1--> 1 --4--> 2           2
  2          3       2 --1--> 3 --2--> 2           2
```

**Complexity.** With B bits in the largest duration, O(nB) preprocessing and space and O(B) time per message. Keep at least one row.

## Python solution

[View the source](./relay_routes.py) · [Shared implementation](../binary_lifting.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.binary_lifting.binary_lifting import JumpTable


def route(next_hop: list[int], messages: list[tuple[int, int]]) -> list[int]:
    if -1 in next_hop:
        raise ValueError("Every relay needs a destination")
    table = JumpTable(next_hop, max((seconds for _, seconds in messages), default=0))
    return [table.jump(start, seconds) for start, seconds in messages]


def main() -> None:
    print(route([1, 2, 3, 4, 2], [(0, 5), (2, 3)]))
    print(route([1, 2, 0], [(0, 10**18), (1, 0)]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/binary_lifting/tests.py TestBinaryLifting.test_relay_routes
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/binary_lifting/03_relay_routes/relay_routes.py
```

```text
[2, 2]
[1, 1]
```
