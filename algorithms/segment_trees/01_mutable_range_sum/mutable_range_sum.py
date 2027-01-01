from operator import add

from algorithms.segment_trees.segment_trees import SegmentTree


def sums(values: list[int], commands: list[tuple[str, int, int]]) -> list[int]:
    tree = SegmentTree(values, add, 0)
    result = []
    for command, a, b in commands:
        if command == "sum":
            result.append(tree.query(a, b))
        elif command == "set":
            tree.set(a, b)
        else:
            raise ValueError("Unknown command")
    return result
