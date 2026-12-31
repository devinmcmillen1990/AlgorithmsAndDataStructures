[Back to Matrix Exponentiation](../README.md)

# Growing Archive

**Topics** Arithmetic sequences, cumulative totals, recurrences with constants, matrix exponentiation

## Problem

An empty archive receives 8 GB of telemetry on day one. Each subsequent upload is 2 GB larger than the previous day's upload. Nothing is removed.

How much data is stored at the end of day 12? How big will the next upload be?

## Answer

The archive holds **228 GB** after day 12. The day 12 upload was 30 GB, and **day 13 will add 32 GB**.

## Decide when to read the state

Take a snapshot at the **end** of each day. Keep the amount already stored, the size of the next upload, and a permanent 1. At day zero, nothing has been uploaded and 8 GB is scheduled for day one. The starting column is `[0, 8, 1]`.

```text
     one day          before            after
   [ 1  1  0 ]       [ total ]       [ total + next ]
   [ 0  1  2 ]   ×   [ next  ]   =   [ next + 2     ]
   [ 0  0  1 ]       [   1   ]       [ 1            ]
```

Both updates read the **old** column. The first row adds the scheduled upload to the archive. Only the second row increases the size for tomorrow. Increasing the upload before adding it would incorrectly store 10 GB on day one.

The third coordinate lets the second row add a fixed 2 GB. The entries track amounts of data, so their sum does not need to equal 1.

## Worked example

| End of day | Uploaded that day | Stored so far | Next upload |
| --- | --- | --- | --- |
| 0 | — | 0 GB | 8 GB |
| 1 | 8 GB | 8 GB | 10 GB |
| 2 | 10 GB | 18 GB | 12 GB |
| 3 | 12 GB | 30 GB | 14 GB |
| 12 | 30 GB | 228 GB | 32 GB |

The power `M¹²` combines all twelve daily updates.

```text
  [ 1  12  132 ]       [ 0 ]       [ 228 ]
  [ 0   1   24 ]   ×   [ 8 ]   =   [  32 ]
  [ 0   0    1 ]       [ 1 ]       [   1 ]
```

The first row accounts for twelve base uploads of 8 GB plus 132 GB of growth. As a second check, the average upload is `(8 + 30) / 2 = 19` GB. Twelve uploads give `12 × 19 = 228` GB.

[Explore the daily totals](../explorer.html#archive)

## Python solution

[View the source](./growing_archive.py) · [Shared matrix operations](../matrix_exponentiation.py)

```python
import sys
from pathlib import Path


if __name__ == "__main__" and not __package__:
    # Allow running this file directly from any working directory.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.matrix_exponentiation.matrix_exponentiation import matrix_power, multiply


def main() -> None:
    # At the end of a day, keep the total, the NEXT upload, and a constant 1.
    day = [
        [1, 1, 0],  # Add the scheduled upload to the archive.
        [0, 1, 2],  # Increase the following upload by 2 GB.
        [0, 0, 1],  # Preserve the constant.
    ]
    initial = [[0], [8], [1]]  # Before the first upload.

    for days in (3, 12):
        state = multiply(matrix_power(day, days), initial)
        print(f"End of day {days}: {state[0][0]} GB stored")
        print(f"  Day {days + 1} upload: {state[1][0]} GB")


if __name__ == "__main__":
    main()
```

## Running the script

Run this command from the repository root. `main()` prints a shorter example followed by the story's result.

```shell
python algorithms/matrix_exponentiation/10_growing_archive/growing_archive.py
```

```text
End of day 3: 30 GB stored
  Day 4 upload: 14 GB
End of day 12: 228 GB stored
  Day 13 upload: 32 GB
```
