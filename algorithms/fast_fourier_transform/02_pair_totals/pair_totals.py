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
