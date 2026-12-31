from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def trib(n: int) -> int:
    """Return T(n) for T(0) = 0, T(1) = 1 and T(2) = 1."""
    # Each step advances the column [T(t + 2), T(t + 1), T(t)] by one term.
    transition = [
        [1, 1, 1],  # Add the three previous values to get T(t + 3).
        [1, 0, 0],  # Keep T(t + 2) in the middle.
        [0, 1, 0],  # Move T(t + 1) to the bottom.
    ]
    initial = [
        [1],  # T(2)
        [1],  # T(1)
        [0],  # T(0)
    ]
    state = multiply(matrix_power(transition, n), initial)
    return state[2][0]  # The bottom entry has advanced from T(0) to T(n).
