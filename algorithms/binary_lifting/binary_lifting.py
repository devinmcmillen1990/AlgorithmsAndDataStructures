class JumpTable:
    """Row j holds destinations after exactly 2**j steps. -1 ends a path."""

    def __init__(self, successor: list[int], limit: int):
        n = len(successor)
        if limit < 0 or any(v < -1 or v >= n for v in successor):
            raise ValueError("Invalid jump limit or successor")
        self.limit = limit
        self.rows = [successor.copy()]
        for _ in range(1, limit.bit_length()):
            prev = self.rows[-1]
            self.rows.append([prev[mid] if mid != -1 else -1 for mid in prev])

    def jump(self, node: int, steps: int) -> int:
        if not 0 <= node < len(self.rows[0]) or not 0 <= steps <= self.limit:
            raise ValueError("Node or jump outside the table")
        while steps and node != -1:
            # Consume only the lowest set bit, skipping unused rows.
            bit = steps & -steps
            node = self.rows[bit.bit_length() - 1][node]
            steps -= bit
        return node
