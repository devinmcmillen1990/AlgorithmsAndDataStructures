from algorithms.binary_lifting.binary_lifting import JumpTable


def ancestors(parent: list[int], queries: list[tuple[int, int]]) -> list[int]:
    table = JumpTable(parent, len(parent))
    return [table.jump(v, k) if k < len(parent) else -1 for v, k in queries]
