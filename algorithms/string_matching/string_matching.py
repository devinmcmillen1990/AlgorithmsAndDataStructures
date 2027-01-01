from collections import deque
from collections.abc import Iterator
from string import ascii_lowercase


def prefix_lengths(pattern: str) -> list[int]:
    """At each position, length of the longest proper prefix that is also a suffix."""
    prefix = [0] * len(pattern)
    matched = 0
    for i in range(1, len(pattern)):
        while matched and pattern[i] != pattern[matched]:
            matched = prefix[matched - 1]
        if pattern[i] == pattern[matched]:
            matched += 1
        prefix[i] = matched
    return prefix


class DictionaryMatcher:
    """Aho–Corasick automaton for lowercase English words."""

    def __init__(self, words: list[str]):
        self.next: list[dict[str, int]] = [{}]
        self.ends: list[list[int]] = [[]]
        for index, word in enumerate(words):
            if not word or any(c not in ascii_lowercase for c in word):
                raise ValueError("Expected nonempty lowercase words")
            node = 0
            for c in word:
                if c not in self.next[node]:
                    self.next[node][c] = len(self.next)
                    self.next.append({})
                    self.ends.append([])
                node = self.next[node][c]
            self.ends[node].append(index)

        fail = [0] * len(self.next)
        self.output = [0] * len(self.next)
        queue = deque(self.next[0].values())
        for c in ascii_lowercase:
            self.next[0].setdefault(c, 0)
        while queue:
            v = queue.popleft()
            for c in ascii_lowercase:
                suffix = self.next[fail[v]][c]
                if c not in self.next[v]:
                    self.next[v][c] = suffix
                    continue
                child = self.next[v][c]
                fail[child] = suffix
                # Link to the nearest terminal suffix without copying its outputs.
                self.output[child] = suffix if self.ends[suffix] else self.output[suffix]
                queue.append(child)

    def matches(self, text: str) -> Iterator[tuple[int, int]]:
        """Yield (exclusive end, pattern index). Other characters break a match."""
        state = 0
        for end, c in enumerate(text, start=1):
            state = self.next[state].get(c, 0)
            node = state
            while node:
                for index in self.ends[node]:
                    yield end, index
                node = self.output[node]
