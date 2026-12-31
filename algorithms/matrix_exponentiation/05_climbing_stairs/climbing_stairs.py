from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def climb_stairs(n: int) -> int:
    """Count ordered climbs to stair n using moves of one or two stairs."""
    # Keep the ways to reach stair t and stair t - 1, newest first.
    transition = [
        [1, 1],  # The last move to t + 1 starts at t or t - 1.
        [1, 0],  # The count for stair t moves down one row.
    ]
    initial = [[1], [0]]  # One empty climb to stair zero, none to stair -1.
    state = multiply(matrix_power(transition, n), initial)
    return state[0][0]
