import sys
from collections import Counter
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.centroid_decomposition.centroid_decomposition import decompose


def deliveries(n: int, roads: list[tuple[int, int]], days: list[tuple[int, int]]) -> list[int]:
    paths = decompose(n, roads)
    active: set[int] = set()
    count = [0] * n
    total = [0] * n
    branch_count: Counter[tuple[int, int]] = Counter()
    branch_sum: Counter[tuple[int, int]] = Counter()
    answers = []
    for depot, driver in days:
        if depot not in active:
            active.add(depot)
            for c, d, b in paths[depot]:
                count[c] += 1
                total[c] += d
                branch_count[c, b] += 1
                branch_sum[c, b] += d

        answer = 0
        for c, d, b in paths[driver]:
            answer += total[c] + d * count[c]
            if b != -1:
                answer -= branch_sum[c, b] + d * branch_count[c, b]
        answers.append(answer)
    return answers


def main() -> None:
    print(deliveries(3, [(0, 1), (1, 2)], [(0, 2), (1, 2)]))
    print(deliveries(2, [(0, 1)], [(1, 1), (1, 0)]))


if __name__ == "__main__":
    main()
