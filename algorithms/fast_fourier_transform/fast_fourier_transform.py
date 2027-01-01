from cmath import exp
from math import pi


def fft(values: list[complex], inverse: bool = False) -> list[complex]:
    """Iterative radix-2 transform. The forward transform has a negative exponent."""
    n = len(values)
    if not n or n & (n - 1):
        raise ValueError("FFT length must be a positive power of two")
    a = list(values)

    # Bit-reversal puts the even/odd recursive subproblems next to each other.
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]

    width = 2
    while width <= n:
        half = width // 2
        angle = (2j if inverse else -2j) * pi / width
        phases = [exp(angle * k) for k in range(half)]
        for start in range(0, n, width):
            for k, phase in enumerate(phases):
                i = start + k
                even, odd = a[i], phase * a[i + half]
                a[i], a[i + half] = even + odd, even - odd
        width *= 2
    return [v / n for v in a] if inverse else a


def convolve(a: list[int], b: list[int]) -> list[int]:
    """Integer convolution for the bounded examples in this section."""
    if not a or not b:
        return []
    if max(len(a), len(b)) > 32768 or any(abs(v) > 1000 for seq in (a, b) for v in seq):
        raise ValueError("Use at most 32768 coefficients per list, each between -1000 and 1000")
    length = len(a) + len(b) - 1
    n = 1 << (length - 1).bit_length()
    left = fft([complex(x) for x in a] + [0j] * (n - len(a)))
    right = fft([complex(x) for x in b] + [0j] * (n - len(b)))
    coefficients = fft([x * y for x, y in zip(left, right)], inverse=True)
    result = []
    for z in coefficients[:length]:
        nearest = round(z.real)
        if abs(z - nearest) > 0.1:
            raise ArithmeticError("Excessive numerical error")
        result.append(nearest)
    return result
