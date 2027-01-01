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
