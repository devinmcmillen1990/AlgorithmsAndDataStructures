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
