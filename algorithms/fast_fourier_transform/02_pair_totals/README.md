[Back to Fast Fourier Transform](../README.md)

# Count Pairs by Total

## Problem

Select one score from each of two nonempty lists. For every possible sum from zero through the two maxima added together, return the number of index pairs with that total. Scores are integers in [0, 32767], with at most 1,000 copies of any score per list.

## Examples

```text
pair_totals([0, 1, 1], [1, 2])  →  [0, 1, 3, 2]
pair_totals([0, 0], [0])  →  [2]
```

## Solution

Use scores as indices and frequencies as coefficients. If score i occurs a times and score j occurs b times, they contribute a·b pairs to index i + j. Convolution aggregates all such choices in one operation.

### First example, step by step

```text
score                 0    1    2
first frequencies     1    2    0
second frequencies    0    1    1

sum 2 = (0 + 2) or (1 + 1)
pairs = 1·1 + 2·1 = 3
```

**Complexity.** For N scores and R possible totals, O(N + R log(R + 1)) time and O(R) auxiliary space.

## Python solution

[View the source](./pair_totals.py) · [Shared implementation](../fast_fourier_transform.py)

```python
from algorithms.fast_fourier_transform.fast_fourier_transform import convolve


def histogram(scores: list[int]) -> list[int]:
    if not scores or not 0 <= min(scores) <= max(scores) < 32768:
        raise ValueError("Expected scores between 0 and 32767")
    counts = [0] * (max(scores) + 1)
    for score in scores:
        counts[score] += 1
    return counts


def pair_totals(a: list[int], b: list[int]) -> list[int]:
    return convolve(histogram(a), histogram(b))
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/fast_fourier_transform/tests.py TestFastFourierTransform.test_pair_totals
```
