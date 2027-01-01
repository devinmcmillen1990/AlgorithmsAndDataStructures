import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.binary_lifting.binary_lifting import JumpTable


def route(next_hop: list[int], messages: list[tuple[int, int]]) -> list[int]:
    if -1 in next_hop:
        raise ValueError("Every relay needs a destination")
    table = JumpTable(next_hop, max((seconds for _, seconds in messages), default=0))
    return [table.jump(start, seconds) for start, seconds in messages]


def main() -> None:
    print(route([1, 2, 3, 4, 2], [(0, 5), (2, 3)]))
    print(route([1, 2, 0], [(0, 10**18), (1, 0)]))


if __name__ == "__main__":
    main()
