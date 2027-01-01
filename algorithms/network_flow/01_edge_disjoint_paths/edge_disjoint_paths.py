from algorithms.network_flow.network_flow import max_flow


def routes(n: int, arcs: list[tuple[int, int]]) -> int:
    edges = [(u, v, 1) for u, v in arcs]
    return max_flow(n, edges, 0, n - 1)[0]
