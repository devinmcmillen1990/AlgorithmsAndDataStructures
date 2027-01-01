[Back to String Matching](../README.md)

# Radio Transcript

## Problem

A relay dropped all the spaces in a lowercase message. A dictionary contains allowed nonempty lowercase English words, reusable without limit. Return the minimum number of words that recover the full message. Return −1 if no segmentation exists.

## Examples

```text
decode("aaaa", ["a", "aa"])  →  2
decode("signal", ["sig", "all"])  →  -1
```

## Solution

Process matches in order of their ending position. Each matching word gives a possible last word for a prefix. Extend the best reachable prefix immediately before that word. For “aaaa” the split “aa aa” uses only two words.

### First example, step by step

```text
prefix        empty    a    aa    aaa    aaaa
fewest words    0      1     1      2       2

For the last position, append "a" to "aaa" for 3 words,
or append "aa" to "aa" for 2 words.
```

**Complexity.** O(L + n + z) time and O(L + n) extra space for total dictionary length L, message length n and z reported matches.

## Python solution

[View the source](./radio_transcript.py) · [Shared implementation](../string_matching.py)

```python
import sys
from pathlib import Path


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from algorithms.string_matching.string_matching import DictionaryMatcher


def decode(message: str, words: list[str]) -> int:
    unreachable = len(message) + 1
    best = [0] + [unreachable] * len(message)
    for end, i in DictionaryMatcher(words).matches(message):
        start = end - len(words[i])
        best[end] = min(best[end], best[start] + 1)
    return best[-1] if best[-1] != unreachable else -1


def main() -> None:
    print(decode("aaaa", ["a", "aa"]))
    print(decode("signal", ["sig", "all"]))


if __name__ == "__main__":
    main()
```

## Running the example and tests

From the repository root, run the [tests](../tests.py) for this problem.

```shell
python algorithms/string_matching/tests.py TestStringMatching.test_radio_transcript
```

Run the script to print both answers in the order shown above.

```shell
python algorithms/string_matching/03_radio_transcript/radio_transcript.py
```

```text
2
-1
```
