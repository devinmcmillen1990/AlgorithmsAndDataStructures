[Back to Matrix Exponentiation](../README.md)

# Alternating Storage Migrations

**Topics** Periodic transitions, matrix multiplication order, matrix exponentiation

## Problem

Pool A starts with 1,024 shards and pool B starts empty. In each odd round, half the shards currently in A move to B. In each even round, one quarter of the shards currently in B move to A. Each transfer moves whole shards for the rounds considered here.

After seven rounds, how many shards are in each pool?

## Answer

**Pool A holds 221 shards. Pool B holds 803.** The total is still 1,024 because each round only transfers shards between the pools.

## Build a rule that repeats

Read the state column as `[A, B]`. In an odd round, A keeps half its contents and B keeps all of its own. In an even round, A keeps its contents and B sends one quarter of its shards back to A.

```text
         odd O                     even E
     [ 1/2   0 ]                 [ 1   1/4 ]
     [ 1/2   1 ]                 [ 0   3/4 ]
```

The same matrix repeats every **two** rounds. An odd round acts first, so it goes on the right in the product.

```text
start ── O ──▶ round 1 ── E ──▶ round 2
  │                                ▲
  └────────── pair = E × O ────────┘

                  [ 1  1/4 ]     [ 1/2  0 ]     [ 5/8  1/4 ]
pair = E × O  =   [ 0  3/4 ]  ×  [ 1/2  1 ]  =  [ 3/8  3/4 ]
```

Check the order with the first pair. The odd move transfers 512 shards to B. The even move then sends 128 back to A. Reversing the order would start with an empty B and leave the pools tied after two rounds.

## Worked example

The call `divmod(7, 2)` returns `(3, 1)`. Apply three complete pairs followed by a final odd move. The full product is `O × (E × O)³ × initial`.

| Round | Transfer | A | B |
| --- | --- | --- | --- |
| 0 | Initial state | 1,024 | 0 |
| 1 | 512 from A to B | 512 | 512 |
| 2 | 128 from B to A | 640 | 384 |
| 3 | 320 from A to B | 320 | 704 |
| 4 | 176 from B to A | 496 | 528 |
| 5 | 248 from A to B | 248 | 776 |
| 6 | 194 from B to A | 442 | 582 |
| 7 | 221 from A to B | 221 | 803 |

After the three pairs, the state is `[442, 582]`. The last odd round moves half of 442, leaving `[221, 803]`. The extra multiplication is needed only for an odd number of rounds.

[Explore the alternating rounds](../explorer.html#migrations)

## Python solution

[View the source](./alternating_storage_migrations.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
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
```

## Running the script

Run this command from the repository root. `main()` prints a shorter example followed by the story's result.

```shell
python algorithms/matrix_exponentiation/12_alternating_storage_migrations/alternating_storage_migrations.py
```

```text
After 2 rounds: A = 640, B = 384, total = 1024
After 7 rounds: A = 221, B = 803, total = 1024
```
