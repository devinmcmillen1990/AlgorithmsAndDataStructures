import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.bitmask_dynamic_programming.bitmask_dynamic_programming import members


def trips(weights: list[int], capacity: int) -> int:
    if capacity <= 0 or any(w <= 0 for w in weights):
        raise ValueError("Weights and capacity must be positive")
    if any(w > capacity for w in weights):
        return -1
    n = len(weights)
    best = [(n + 1, 0)] * (1 << n)
    best[0] = (0, 0)
    for mask in range(1, len(best)):
        for i in members(mask):
            rides, load = best[mask ^ (1 << i)]
            if rides and load + weights[i] <= capacity:
                candidate = (rides, load + weights[i])
            else:
                candidate = (rides + 1, weights[i])
            best[mask] = min(best[mask], candidate)
    return best[-1][0]


def main() -> None:
    print(trips([4, 8, 6, 2], 10))
    print(trips([7, 7, 7], 12))


if __name__ == "__main__":
    main()
