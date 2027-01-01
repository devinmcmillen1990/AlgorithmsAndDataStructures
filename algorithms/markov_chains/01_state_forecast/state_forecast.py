from algorithms.markov_chains.markov_chains import Weights, probabilities
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power


def forecast(weights: Weights, start: int, steps: int) -> list[float]:
    if not 0 <= start < len(weights):
        raise ValueError("Unknown start state")
    transition = [[float(x) for x in row] for row in probabilities(weights)]
    future = matrix_power(transition, steps)
    return [float(row[start]) for row in future]
