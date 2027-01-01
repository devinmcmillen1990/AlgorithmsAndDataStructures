[Back to Segment Trees](../README.md)

# Hotel Bookings

## Problem

Groups arrive at a row of hotels with nonnegative room counts. Each positive group must stay together at the first hotel with enough rooms. Return zero-based hotel indices in arrival order, or −1 when no hotel can accommodate a group. Deduct rooms immediately.

## Examples

```text
book([3, 5, 2], [2, 3, 3, 1])  →  [0, 1, -1, 0]
book([0, 8], [8, 1])  →  [1, -1]
```

## Solution

Store the maximum vacancy below each node. Prefer the left child whenever it can accommodate the group. Otherwise only the right child can work. The root rules out impossible bookings immediately. In the first example, the first hotel has only one room left after booking two.

### First example, step by step

```text
request    remaining rooms    hotel     reason
   2       [1, 5, 2]            0       leftmost fit
   3       [1, 2, 2]            1       hotel 0 has one room
   3       [1, 2, 2]           −1       root maximum is 2
   1       [0, 2, 2]            0       exact fit
```

**Complexity.** O(n + q log(n + 1)) time for n positive and O(n) working space.

## Python solution

[View the source](./hotel_bookings.py) · [Shared implementation](../segment_trees.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.segment_trees.segment_trees import SegmentTree


def book(rooms: list[int], groups: list[int]) -> list[int]:
    tree = SegmentTree(rooms, max, 0)
    assigned = []
    for need in groups:
        if need <= 0:
            raise ValueError("Bookings must request at least one room")
        if tree.data[1] < need:
            assigned.append(-1)
            continue
        node = 1
        while node < tree.size:
            node *= 2
            if tree.data[node] < need:
                node += 1
        index = node - tree.size
        tree.set(index, tree.data[node] - need)
        assigned.append(index)
    return assigned


def main() -> None:
    print(book([3, 5, 2], [2, 3, 3, 1]))
    print(book([0, 8], [8, 1]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/segment_trees/tests.py TestSegmentTrees.test_hotel_bookings
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/segment_trees/03_hotel_bookings/hotel_bookings.py
```

```text
[0, 1, -1, 0]
[1, -1]
```
