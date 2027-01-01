from fractions import Fraction


Weights = list[list[int]]


def probabilities(weights: Weights) -> list[list[Fraction]]:
    """Normalize each source column of a square matrix of nonnegative counts."""
    n = len(weights)
    if not n or any(len(row) != n for row in weights):
        raise ValueError("Expected a nonempty square matrix")
    if any(type(v) is not int or v < 0 for row in weights for v in row):
        raise ValueError("Weights must be nonnegative integers")
    totals = [sum(col) for col in zip(*weights)]
    if 0 in totals:
        raise ValueError("Every state needs at least one outgoing transition")
    return [[Fraction(value, totals[j]) for j, value in enumerate(row)] for row in weights]


def first_step(weights: Weights, stop: dict[int, int], reward: int) -> list[Fraction]:
    """Expected reward per move until stopping, plus a fixed payoff at each stop."""
    p = probabilities(weights)
    n = len(p)
    if not stop or any(not 0 <= v < n for v in stop):
        raise ValueError("Invalid stopping states")
    rows = []
    for source in range(n):
        row = [Fraction(int(source == i)) for i in range(n)]
        if source in stop:
            row.append(Fraction(stop[source]))
        else:
            # E[source] - sum(P[dest][source] * E[dest]) = reward
            for dest in range(n):
                row[dest] -= p[dest][source]
            row.append(Fraction(reward))
        rows.append(row)

    for col in range(n):
        pivot = next((r for r in range(col, n) if rows[r][col]), None)
        if pivot is None:
            raise ValueError("Some states cannot reach a stop")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [x / divisor for x in rows[col]]
        for i, row in enumerate(rows):
            if i != col and row[col]:
                scale = row[col]
                rows[i] = [x - scale * y for x, y in zip(row, rows[col])]
    return [row[-1] for row in rows]
