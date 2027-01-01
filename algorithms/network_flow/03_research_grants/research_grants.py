import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.network_flow.network_flow import max_flow


def grant_value(values: list[int], requires: list[tuple[int, int]]) -> int:
    source = len(values)
    sink = source + 1
    profit = sum(v for v in values if v > 0)
    edges = []
    for i, v in enumerate(values):
        if v > 0:
            edges.append((source, i, v))
        elif v < 0:
            edges.append((i, sink, -v))
    for a, b in requires:
        if not (0 <= a < source and 0 <= b < source):
            raise ValueError("Unknown project")
        edges.append((a, b, profit + 1))
    lost, _ = max_flow(sink + 1, edges, source, sink)
    return profit - lost


def main() -> None:
    print(grant_value([6, 5, -8], [(0, 2), (1, 2)]))
    print(grant_value([4, -9], [(0, 1)]))


if __name__ == "__main__":
    main()
