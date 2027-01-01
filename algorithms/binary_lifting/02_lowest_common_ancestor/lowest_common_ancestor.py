from algorithms.binary_lifting.binary_lifting import JumpTable


def common_ancestors(parent: list[int], pairs: list[tuple[int, int]]) -> list[int]:
    if not parent or parent[0] != -1:
        raise ValueError("Node zero must be the root")
    depth = [0] * len(parent)
    for node in range(1, len(parent)):
        if not 0 <= parent[node] < node:
            raise ValueError("Parents must precede their children")
        depth[node] = depth[parent[node]] + 1

    table = JumpTable(parent, len(parent))
    answers = []
    for a, b in pairs:
        if depth[a] < depth[b]:
            a, b = b, a
        a = table.jump(a, depth[a] - depth[b])
        if a != b:
            for row in reversed(table.rows):
                # At equal depths an overshoot sends both nodes to -1.
                if row[a] != row[b]:
                    a, b = row[a], row[b]
            a = parent[a]
        answers.append(a)
    return answers
