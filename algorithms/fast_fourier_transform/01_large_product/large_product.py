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
