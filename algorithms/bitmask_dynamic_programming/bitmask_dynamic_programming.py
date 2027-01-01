from collections.abc import Iterator


def members(mask: int) -> Iterator[int]:
    """Yield the indices of set bits, from least to most significant."""
    if mask < 0:
        raise ValueError("A subset mask must be nonnegative")
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit
