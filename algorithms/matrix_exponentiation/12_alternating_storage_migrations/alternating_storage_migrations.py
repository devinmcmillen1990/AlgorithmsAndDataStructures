import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # The column holds the shard counts in A and B, in that order.
    odd = [
        [0.5, 0.0],
        [0.5, 1.0],
    ]
    even = [
        [1.0, 0.25],
        [0.0, 0.75],
    ]
    initial = [[1024.0], [0.0]]
    pair = multiply(even, odd)  # The rightmost matrix acts first.

    for rounds in (2, 7):
        pairs, extra_odd = divmod(rounds, 2)
        state = multiply(matrix_power(pair, pairs), initial)
        if extra_odd:
            state = multiply(odd, state)
        # Halves and quarters are exact here. Never round away a partial shard.
        a, b = state[0][0], state[1][0]
        if not (a.is_integer() and b.is_integer()):
            raise ValueError("This round would require fractional shards")
        print(f"After {rounds} rounds: A = {int(a)}, B = {int(b)}, total = {int(a + b)}")


if __name__ == "__main__":
    main()
