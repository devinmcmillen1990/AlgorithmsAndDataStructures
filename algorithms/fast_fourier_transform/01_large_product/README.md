[Back to Fast Fourier Transform](../README.md)

# Multiply Long Decimal Strings

## Problem

Given two nonempty strings of at most 32,768 ASCII decimal digits each, return the product without converting an entire input to an integer. Strip leading zeroes and return "0" for a zero result.

## Examples

```text
multiply_digits("12", "34")  →  "408"
multiply_digits("0099", "99")  →  "9801"
```

## Solution

Reverse the digits so the index is the power of ten. Convolution gives the uncarried totals at every position. Process positions from low to high to normalize each digit. For 12 times 34 the raw coefficients are 8, 10, 3. The carry changes the final digit to 4.

### First example, step by step

```text
position    raw coefficient      incoming carry    digit    carry out
ones        2·4 = 8                    0              8         0
tens        2·3 + 1·4 = 10             0              0         1
hundreds    1·3 = 3                    1              4         0

Read the digits in reverse order → 408
```

**Complexity.** For total input length N, O(N log N) arithmetic operations and O(N) space.

## Python solution

[View the source](./large_product.py) · [Shared implementation](../fast_fourier_transform.py)

```python
from algorithms.fast_fourier_transform.fast_fourier_transform import convolve


def multiply_digits(a: str, b: str) -> str:
    if not all(s.isascii() and s.isdigit() for s in (a, b)):
        raise ValueError("Expected unsigned decimal strings")
    raw = convolve([int(c) for c in reversed(a)], [int(c) for c in reversed(b)])
    digits = []
    carry = 0
    for coefficient in raw:
        carry, digit = divmod(coefficient + carry, 10)
        digits.append(str(digit))
    while carry:
        carry, digit = divmod(carry, 10)
        digits.append(str(digit))
    return "".join(reversed(digits)).lstrip("0") or "0"
```

## Running the tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/fast_fourier_transform/tests.py TestFastFourierTransform.test_large_product
```
