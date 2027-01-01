from algorithms.network_flow.network_flow import max_flow


def matching(options: list[list[int]], shifts: int) -> int:
    workers = len(options)
    if shifts < 0 or any(not 0 <= s < shifts for row in options for s in row):
        raise ValueError("Unknown shift")
    source = workers + shifts
    sink = source + 1
    edges = [(source, w, 1) for w in range(workers)]
    edges.extend((w, workers + s, 1) for w, row in enumerate(options) for s in row)
    edges.extend((workers + s, sink, 1) for s in range(shifts))
    return max_flow(sink + 1, edges, source, sink)[0]
