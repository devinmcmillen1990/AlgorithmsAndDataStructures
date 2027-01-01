[Back to Fast Fourier Transform](../README.md)

# Align a Sensor Template

## Problem

A sensor records integer samples. Slide a shorter reference over all complete windows and return the earliest start with minimum total squared error. Both lists are nonempty, with lengths up to 32,768 and entries between −1,000 and 1,000.

## Examples

```text
align([5, 2, 3, 1, 0], [3, 1])  →  2
align([0, -1, 0, -1], [0, -1])  →  0
```

## Solution

Reverse the template before convolution to compute every sliding dot product. For a window starting at i, entry i + m − 1 pairs each position with the matching template position. Expand (a − b)² and combine those products with prefix sums of squares. Strict improvement preserves the earliest tie.

### First example, step by step

```text
start    window    dot product    squared error
  0      [5, 2]        17         29 + 10 − 34 = 5
  1      [2, 3]         9         13 + 10 − 18 = 5
  2      [3, 1]        10         10 + 10 − 20 = 0
  3      [1, 0]         3          1 + 10 −  6 = 5
```

**Complexity.** For n samples and m reference entries, O((n + m) log(n + m)) time and O(n + m) space.

## Python solution

[View the source](./sensor_alignment.py) · [Shared implementation](../fast_fourier_transform.py)

```python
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
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/fast_fourier_transform/tests.py TestFastFourierTransform.test_sensor_alignment
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/fast_fourier_transform/03_sensor_alignment/sensor_alignment.py
```

```text
2
0
```
