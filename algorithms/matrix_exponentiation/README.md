[Back to Algorithms](../README.md)

# Matrix Exponentiation

If the same rule moves a system forward by one step, can we jump straight to step `n`? When the rule is a matrix `M`, the answer is **apply `M^n` to the starting state**. Squaring the matrix lets us build jumps of 2, 4, 8, and more steps without visiting every intermediate state.

[Explore the calculations](./explorer.html) by opening `explorer.html` in a browser from your local copy. Try changing the step, then select an entry in the result to see which row and column produced it. The examples below also work directly in Markdown.

## Examples

A **state** is the column of values we need to carry into the next step. Read each column below from top to bottom.

| Problem | State at step `t` | What one step does | Answer |
| --- | --- | --- | --- |
| [Nth Fibonacci number](./01_nth_fibonacci/README.md) | `[F(t+1), F(t)]` | Add two terms and shift the newer one down. | Bottom entry |
| [Nth Tribonacci number](./02_nth_tribonacci/README.md) | `[T(t+2), T(t+1), T(t)]` | Add three terms and shift two down. | Bottom entry |
| [Counting walks in a graph](./03_counting_walks_in_a_graph/README.md) | Walk counts at each vertex | Extend each walk by exactly one edge. | Destination entry |
| [Recurrence with a constant](./04_recurrence_with_a_constant/README.md) | `[jobs(t), 1]` | Double the jobs, add three, and keep the 1. | Top entry |
| [Climbing stairs](./05_climbing_stairs/README.md) | Counts for the last two stairs | Add climbs ending with a move of 1 or 2. | Top entry |
| [Modified climbing stairs](./06_modified_climbing_stairs/README.md) | Counts for the last five stairs | Use only the counts for final moves of 1, 3, or 5. | Top entry |

## Story problems

For each story, ask what information from the past can affect the next step. That determines the rows of the state column. Each guide shows a shorter example and the answer to the original question.

| Story | What to track | What to read from the result |
| --- | --- | --- |
| [Ten Minutes to Demo](./07_ten_minutes_to_demo/README.md) | Current health or a history of successful checks | Probability of passing each teammate's test |
| [Four-Hour Support Promise](./08_four_hour_support_promise/README.md) | Triage, specialist, closed | Total closed, newly closed, and still open |
| [Scheduling a GPU Overnight](./09_scheduling_a_gpu_overnight/README.md) | Schedules ending in zero, one, or two batch jobs | Sum of all three counts |
| [Growing Archive](./10_growing_archive/README.md) | Total stored, next upload, constant 1 | The first two entries |
| [An Alarm with Memory](./11_an_alarm_with_memory/README.md) | Clear, one high, tripped | Probability of having tripped by a given reading |
| [Alternating Storage Migrations](./12_alternating_storage_migrations/README.md) | Shards in each pool | Both counts after complete pairs and any final odd round |

In the server, ticket, and alarm stories, the state is a probability distribution. Each column of a **Markov transition matrix** gives the possible outcomes from one current state and sums to 1. An absorbing state keeps all the probability that reaches it.

The other stories use the same multiplication with different units. A schedule can branch into two possible schedules. The archive can grow. Pool transfers conserve the number of shards, and a pair of rounds provides the repeating transition.

## How to build a transition matrix

Start by writing down the values for **one** step. For Fibonacci, if the current column holds `a` and `b`, the next column should hold `a + b` and `a`. Each output gets one row of coefficients.

```text
  transition      current        next
    [ 1  1 ]       [ a ]       [ 1·a + 1·b ]       [ a + b ]
    [ 1  0 ]   ×   [ b ]   =   [ 1·a + 0·b ]   =   [   a   ]
```

The first row adds both inputs. The second row copies the first input. This is the entire rule for one step. If you are unsure about a matrix, multiply it by a small starting column by hand before raising it to any power.

## How multiplication fills one cell

In `A × B`, each entry pairs **one row of A** with **one column of B**. The number of columns in `A` must equal the number of rows in `B`. These are the dimensions that disappear from the result.

```text
        A                 B             A × B
      2 × 3             3 × 2           2 × 2

                      [  7   8 ]
   [ 1  2  3 ]    ×   [  9  10 ]   =   [  58   64 ]
   [ 4  5  6 ]        [ 11  12 ]       [ 139  154 ]
```

To compute the top-right entry `result[0][1]`, keep row `i = 0` and column `j = 1` fixed. The inner loop moves `k` across the row and down the column.

| `k` | `A[0][k]` | `B[k][1]` | Product | Running total |
| --- | --- | --- | --- | --- |
| 0 | 1 | 8 | 8 | 8 |
| 1 | 2 | 10 | 20 | 28 |
| 2 | 3 | 12 | 36 | 64 |

That is why [the Python implementation](./matrix_exponentiation.py) uses `result[i][j] += A[i][k] * B[k][j]`. The `+=` preserves the earlier products. The right-hand indices `[k][j]` keep the column fixed.

## From one step to many

Write `s₀` for the starting column. Repeated application of the same transition gives the following states.

```text
s₀  ─── M ──▶  s₁  ─── M ──▶  s₂  ─── M ──▶  s₃
 │                              ▲               ▲
 ├─────────── M² ───────────────┘               │
 └────────────────── M³ ────────────────────────┘
```

Grouping the multiplications makes the jump possible. For example, `M × (M × s₀) = (M × M) × s₀`. The order stays the same. In general, swapping two matrices changes their product.

- **Zero steps.** `M^0` is the identity matrix `I`, with ones on its diagonal. Multiplying by it leaves the state unchanged.
- **One step.** `M^1 = M`.
- **Two steps.** `M^2 = M × M`. This is a matrix product. Squaring each individual entry would give a different operation.

## Why exponentiation by squaring works

To build `M^13`, split 13 into powers of two. The binary digits `1101` tell us to use jumps of 8, 4, and 1. The Python loop reads the bits from right to left, starting with the one-step jump.

```text
jump size       1          2          4          8
power           M ─square▶ M² ─square▶ M⁴ ─square▶ M⁸
use it?         yes        no         yes        yes

combined        M × M⁴ × M⁸ = M¹³
```

The loop keeps a running product called `result`, initially `I`. The variable `base` is the current jump. At the start of each iteration, **`result × base^n` still equals the requested power**.

| Remaining `n` | `base` | Action | `result` after the action | Next `n` |
| --- | --- | --- | --- | --- |
| 13 | `M` | Odd. Take one factor. | `M` | 6 |
| 6 | `M²` | Even. All factors can pair up. | `M` | 3 |
| 3 | `M⁴` | Odd. Multiply by `M⁴`. | `M⁵` | 1 |
| 1 | `M⁸` | Odd. Multiply by `M⁸`. | `M¹³` | 0 |

After taking an odd factor, the remaining factors come in pairs. Each pair becomes one copy of `base × base`, so we halve the remaining exponent with `n //= 2` and square the base. When `n` reaches zero, there is nothing left to square.

## Try it in Python

Run this from the repository root. The shared functions return new lists and leave the inputs unchanged.

```python
from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply

M = [[1, 1], [1, 0]]
initial = [[1], [0]]

assert matrix_power(M, 0) == [[1, 0], [0, 1]]
assert matrix_power(M, 6) == [[13, 8], [8, 5]]
assert multiply(matrix_power(M, 6), initial) == [[13], [8]]
```

## Inputs and cost

- `multiply(A, B)` accepts compatible, nonempty rectangular matrices. For shapes `r × p` and `p × c`, it performs `O(r · p · c)` arithmetic operations and stores `r × c` output entries.
- `matrix_power(M, n)` requires a square matrix and a nonnegative integer exponent. Validation runs even for `n = 0`.
- Entries may be Python integers or floats. Invalid types, including booleans, raise `TypeError`. Empty or uneven rows, incompatible shapes, and negative exponents raise `ValueError`.
- For a `d × d` matrix and positive `n`, repeated squaring uses `O(d³ log(n + 1))` arithmetic operations and `O(d²)` matrix entries. Power zero needs `O(d²)` work to validate the matrix and construct the identity.
- These counts treat arithmetic as one operation. Python integers grow as the answers grow, so very large numbers take more time and memory per entry.

## Running the tests and stories

From the repository root, run the [shared tests and the first six example suites](./tests.py) with one command.

```shell
python algorithms/matrix_exponentiation/tests.py
```

The six story folders each have a standalone `main()` and sample output in their README. For example, run the server demo from the repository root.

```shell
python algorithms/matrix_exponentiation/07_ten_minutes_to_demo/ten_minutes_to_demo.py
```

All of the Python examples and tests use only the standard library.
