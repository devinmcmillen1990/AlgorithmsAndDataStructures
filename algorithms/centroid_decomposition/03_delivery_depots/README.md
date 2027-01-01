[Back to Centroid Decomposition](../README.md)

# Delivery Depots

## Problem

A depot opens at one town each morning and stays open. Each afternoon a driver in another or the same town must visit each open depot on a separate one-way trip from that town. Given (new_depot, driver) pairs, return total road distances per afternoon. Reopening a depot has no effect.

## Examples

```text
deliveries(3, [(0, 1), (1, 2)], [(0, 2), (1, 2)])  →  [2, 3]
deliveries(2, [(0, 1)], [(1, 1), (1, 0)])  →  [0, 1]
```

## Solution

Maintain counts and sums of distances at each centroid and within each branch. For a driver at distance d from a center, every depot outside the driver’s branch contributes d plus its distance to the center. Subtract that branch and let deeper centers handle it. When the driver is the center, include all depots there.

### First example, step by step

```text
towns         0 — 1 — 2
day 1         driver 2 → depot 0                    2 roads
day 2         driver 2 → depot 0 and depot 1    2 + 1 roads

Opening the second depot adds only its new contribution.
```

**Complexity.** O(n log(n + 1)) preprocessing and space, then O(log(n + 1)) expected time per day.

## Python solution

[View the source](./delivery_depots.py) · [Shared implementation](../centroid_decomposition.py)

```python
import sys
from collections import Counter
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.centroid_decomposition.centroid_decomposition import decompose


def deliveries(n: int, roads: list[tuple[int, int]], days: list[tuple[int, int]]) -> list[int]:
    paths = decompose(n, roads)
    active: set[int] = set()
    count = [0] * n
    total = [0] * n
    branch_count: Counter[tuple[int, int]] = Counter()
    branch_sum: Counter[tuple[int, int]] = Counter()
    answers = []
    for depot, driver in days:
        if depot not in active:
            active.add(depot)
            for c, d, b in paths[depot]:
                count[c] += 1
                total[c] += d
                branch_count[c, b] += 1
                branch_sum[c, b] += d

        answer = 0
        for c, d, b in paths[driver]:
            answer += total[c] + d * count[c]
            if b != -1:
                answer -= branch_sum[c, b] + d * branch_count[c, b]
        answers.append(answer)
    return answers


def main() -> None:
    print(deliveries(3, [(0, 1), (1, 2)], [(0, 2), (1, 2)]))
    print(deliveries(2, [(0, 1)], [(1, 1), (1, 0)]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/centroid_decomposition/tests.py TestCentroidDecomposition.test_delivery_depots
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/centroid_decomposition/03_delivery_depots/delivery_depots.py
```

```text
[2, 3]
[0, 1]
```
