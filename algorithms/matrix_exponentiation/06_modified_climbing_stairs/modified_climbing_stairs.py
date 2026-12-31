from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def modified_climb_stairs(n: int) -> int:
    """Count ordered climbs to stair n using moves of one, three, or five stairs."""
    # To reach t + 1, the last move must start at t, t - 2, or t - 4.
    transition = [
        [1, 0, 1, 0, 1],  # Sum only the allowed starting positions.
        [1, 0, 0, 0, 0],  # Shift the four newest counts down one row.
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0],
    ]
    initial = [[1], [0], [0], [0], [0]]  # One empty climb, none below zero.
    state = multiply(matrix_power(transition, n), initial)
    return state[0][0]
