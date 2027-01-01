from fractions import Fraction

from algorithms.linear_programming.linear_programming import maximize


def profit(margins: list[int], usage: list[list[int]], capacity: list[int]) -> Fraction:
    value, _ = maximize(margins, usage, capacity)
    return value
