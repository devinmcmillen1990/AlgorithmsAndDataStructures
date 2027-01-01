import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.fast_fourier_transform.fast_fourier_transform import convolve


def align(samples: list[int], template: list[int]) -> int:
    m = len(template)
    if not 0 < m <= len(samples):
        raise ValueError("The nonempty template must fit")
    dots = convolve(samples, template[::-1])
    prefix = [0]
    for value in samples:
        prefix.append(prefix[-1] + value * value)
    reference = sum(x * x for x in template)

    def error(i: int) -> int:
        return prefix[i + m] - prefix[i] + reference - 2 * dots[i + m - 1]

    return min(range(len(samples) - m + 1), key=error)


def main() -> None:
    print(align([5, 2, 3, 1, 0], [3, 1]))
    print(align([0, -1, 0, -1], [0, -1]))


if __name__ == "__main__":
    main()
