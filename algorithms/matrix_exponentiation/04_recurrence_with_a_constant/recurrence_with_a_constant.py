from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def job_count(n: int) -> int:
    """Return the jobs in round n, starting with one job in round zero."""
    # Extend the state with a permanent 1 so multiplication can add 3.
    transition = [
        [2, 3],  # Next job count = 2 * current jobs + 3 * 1.
        [0, 1],  # Preserve the 1 for the next round.
    ]
    initial = [[1], [1]]  # One starting job and the constant coordinate.
    state = multiply(matrix_power(transition, n), initial)
    return state[0][0]
