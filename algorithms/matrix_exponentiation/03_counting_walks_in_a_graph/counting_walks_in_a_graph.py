from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power


def count_walks(graph: list[list[int]], start: int, end: int, steps: int) -> int:
    """Count walks of exactly steps edges. graph[v][u] counts edges from u to v."""
    for name, vertex in (("start", start), ("end", end)):
        if type(vertex) is not int:
            raise TypeError(f"{name} must be an integer vertex index")
        if not 0 <= vertex < len(graph):
            raise ValueError(f"{name} is outside the graph")

    for row in graph:
        for count in row:
            if type(count) is not int:
                raise TypeError("Edge counts must be integers")
            if count < 0:
                raise ValueError("Edge counts must be nonnegative")

    # Column start gives the counts from that vertex to every destination.
    # At zero steps the identity counts one way to stay at the start.
    walks = matrix_power(graph, steps)
    return walks[end][start]
