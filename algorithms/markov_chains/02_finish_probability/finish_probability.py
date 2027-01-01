from fractions import Fraction

from algorithms.markov_chains.markov_chains import Weights, first_step


def chance(weights: Weights, start: int, goal: int, failure: int) -> Fraction:
    if goal == failure or not 0 <= start < len(weights):
        raise ValueError("Invalid start or indistinguishable outcomes")
    return first_step(weights, {goal: 1, failure: 0}, reward=0)[start]
