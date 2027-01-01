from algorithms.centroid_decomposition.centroid_decomposition import decompose


def nearest(n: int, edges: list[tuple[int, int]], events: list[tuple[str, int]]) -> list[int]:
    paths = decompose(n, edges)
    best = [n] * n
    answers = []
    for op, v in events:
        if op == "on":
            for c, d, _ in paths[v]:
                best[c] = min(best[c], d)
        elif op == "ask":
            distance = min(d + best[c] for c, d, _ in paths[v])
            answers.append(distance if distance < n else -1)
        else:
            raise ValueError("Unknown event")
    return answers
