[Back to Matrix Exponentiation](../README.md)

# Four-Hour Support Promise

**Topics** Absorbing Markov chains, first passage probabilities, matrix exponentiation

## Problem

A customer opens a ticket at noon. It starts in triage. At each hourly review, the support desk updates its status once, based on its current status.

- In triage, 50% stay there, 30% go to a specialist, and 20% close.
- With a specialist, 10% return to triage, 50% stay, and 40% close.
- A closed ticket cannot reopen.

The desk promises to close at least 70% of these tickets within four hours. Does the model meet that target? What is the chance the ticket first closes at the 4 p.m. review? What is the chance it is still open immediately afterward?

## Answer

**Yes. By 4 p.m., 72.36% of tickets have closed.** Of all tickets that started in triage, **12.76%** first close at the fourth review and **27.64%** remain open afterward.

## Distinguish “by” from “at”

Use the state column `[triage, specialist, closed]`. At noon the column is `[1, 0, 0]`. Read down each matrix column to follow a ticket through one review.

```text
                  from triage  specialist  closed
  to triage         [  0.50       0.10       0  ]
  to specialist     [  0.30       0.50       0  ]
  to closed         [  0.20       0.40       1  ]
```

The 1 in the bottom-right corner keeps previously closed tickets in the closed state. This makes the third entry the cumulative probability of closing **by** that review.

| Time | Triage | Specialist | Closed by now | First closed at this review |
| --- | --- | --- | --- | --- |
| Noon | 100% | 0% | 0% | — |
| 1 p.m. | 50% | 30% | 20% | 20% |
| 2 p.m. | 28% | 30% | 42% | 22% |
| 3 p.m. | 17% | 23.4% | 59.6% | 17.6% |
| 4 p.m. | 10.84% | 16.8% | 72.36% | 12.76% |

For the fourth review, first apply `M³` to the noon column. Then multiply once more by `M`.

- **First closed at 4 p.m.** The increase in closed tickets is `72.36% − 59.60% = 12.76%`. Equivalently, 20% of the triage group and 40% of the specialist group close at that review.
- **Still open.** The first two entries add to `10.84% + 16.80% = 27.64%`.

[Explore the hourly reviews](../explorer.html#support)

## Python solution

[View the source](./four_hour_support_promise.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # State order is triage, specialist, closed. A closed ticket stays closed.
    review = [
        [0.50, 0.10, 0.00],
        [0.30, 0.50, 0.00],
        [0.20, 0.40, 1.00],
    ]
    noon = [[1.0], [0.0], [0.0]]

    for hours in (2, 4):
        before = multiply(matrix_power(review, hours - 1), noon)
        after = multiply(review, before)
        closed = after[2][0]
        # Only the increase in the closed state belongs to this review.
        first_closed = closed - before[2][0]
        still_open = after[0][0] + after[1][0]
        print(f"{hours} p.m. review")
        print(f"  Closed by now: {closed:.2%}")
        print(f"  First closed at this review: {first_closed:.2%}")
        print(f"  Still open: {still_open:.2%}")
        if hours == 4:
            print(f"  Four-hour target of 70% met: {'yes' if closed >= 0.70 else 'no'}")


if __name__ == "__main__":
    main()
```

## Running the script

Run this command from the repository root. `main()` prints a shorter example followed by the story's result.

```shell
python algorithms/matrix_exponentiation/08_four_hour_support_promise/four_hour_support_promise.py
```

```text
2 p.m. review
  Closed by now: 42.00%
  First closed at this review: 22.00%
  Still open: 58.00%
4 p.m. review
  Closed by now: 72.36%
  First closed at this review: 12.76%
  Still open: 27.64%
  Four-hour target of 70% met: yes
```
