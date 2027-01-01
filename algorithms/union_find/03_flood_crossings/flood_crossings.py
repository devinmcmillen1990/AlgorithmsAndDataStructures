import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.union_find.union_find import UnionFind


def crossings(n: int, trails: list[tuple[int, int, int]],
              trips: list[tuple[int, int, int]]) -> list[bool]:
    groups = UnionFind(n)
    edges = sorted(trails, key=lambda e: -e[2])
    answers = [False] * len(trips)
    i = 0
    for index in sorted(range(len(trips)), key=lambda j: -trips[j][2]):
        a, b, water = trips[index]
        while i < len(edges) and edges[i][2] >= water:
            groups.union(edges[i][0], edges[i][1])
            i += 1
        answers[index] = groups.find(a) == groups.find(b)
    return answers


def main() -> None:
    print(crossings(3, [(0, 1, 5), (1, 2, 3)], [(0, 2, 3), (0, 2, 4)]))
    print(crossings(2, [], [(0, 0, 9), (0, 1, 0)]))


if __name__ == "__main__":
    main()
