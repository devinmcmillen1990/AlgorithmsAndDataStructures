from collections.abc import Callable
from typing import Generic, TypeVar


T = TypeVar("T")


class SegmentTree(Generic[T]):
    def __init__(self, values: list[T], combine: Callable[[T, T], T], identity: T):
        self.n = len(values)
        self.size = 1 << max(0, self.n - 1).bit_length()
        self.combine = combine
        self.identity = identity
        self.data = [identity] * (2 * self.size)
        self.data[self.size:self.size + self.n] = values
        for i in range(self.size - 1, 0, -1):
            self._pull(i)

    def _pull(self, i: int) -> None:
        self.data[i] = self.combine(self.data[2 * i], self.data[2 * i + 1])

    def set(self, index: int, value: T) -> None:
        if not 0 <= index < self.n:
            raise IndexError("Index out of range")
        i = index + self.size
        self.data[i] = value
        while i > 1:
            i //= 2
            self._pull(i)

    def query(self, left: int, right: int) -> T:
        """Combine [left, right) in order, including noncommutative operations."""
        if not 0 <= left <= right <= self.n:
            raise IndexError("Invalid interval")
        left += self.size
        right += self.size
        prefix = suffix = self.identity
        while left < right:
            if left % 2:
                prefix = self.combine(prefix, self.data[left])
                left += 1
            if right % 2:
                right -= 1
                # Right-side blocks arrive from right to left, so prepend each one.
                suffix = self.combine(self.data[right], suffix)
            left //= 2
            right //= 2
        return self.combine(prefix, suffix)
