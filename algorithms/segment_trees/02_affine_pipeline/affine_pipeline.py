from algorithms.segment_trees.segment_trees import SegmentTree


MOD = 1_000_000_007
Stage = tuple[int, int]


def compose(first: Stage, second: Stage) -> Stage:
    a, b = first
    c, d = second
    return c * a % MOD, (c * b + d) % MOD


def pipeline(stages: list[Stage], commands: list[tuple[str, int, int, int]]) -> list[int]:
    tree = SegmentTree(stages, compose, (1, 0))
    results = []
    for op, i, j, x in commands:
        if op == "set":
            tree.set(i, (j, x))
        elif op == "run":
            a, b = tree.query(i, j)
            results.append((a * x + b) % MOD)
        else:
            raise ValueError("Unknown command")
    return results
