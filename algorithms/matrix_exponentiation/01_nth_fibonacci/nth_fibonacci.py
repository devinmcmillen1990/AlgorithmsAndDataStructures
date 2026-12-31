from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power


def fib(n: int) -> int:
    """Return F(n) for F(0) = 0 and F(1) = 1."""
    # Read the state from top to bottom as F(t + 1), F(t).
    transition = [
        [1, 1],  # Add the two entries to get F(t + 2).
        [1, 0],  # Move F(t + 1) down one row.
    ]
    power = matrix_power(transition, n)

    # The initial column is [1, 0]. Multiplying by it selects column 0
    # of the power, whose bottom entry is F(n).
    return power[1][0]
