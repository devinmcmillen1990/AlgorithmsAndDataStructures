from fractions import Fraction


def maximize(c: list[int], a: list[list[int]], b: list[int]) -> tuple[Fraction, list[Fraction]]:
    """Maximize c·x under Ax <= b, x >= 0, starting at the feasible origin."""
    m, n = len(b), len(c)
    if len(a) != m or any(len(row) != n for row in a):
        raise ValueError("Each bound needs one coefficient per variable")
    if any(type(v) is not int for row in [c, b, *a] for v in row):
        raise TypeError("Expected integer coefficients")
    if any(bound < 0 for bound in b):
        raise ValueError("This solver requires a feasible origin")

    basis = list(range(n, n + m))
    rows = []
    for i, row in enumerate(a):
        slack = [int(i == j) for j in range(m)]
        rows.append(list(map(Fraction, [*row, *slack, b[i]])))
    # The last row represents z - c·x = 0. A negative coefficient can improve z.
    rows.append([Fraction(-v) for v in c] + [Fraction(0)] * (m + 1))

    while True:
        col = next((j for j in range(n + m) if rows[-1][j] < 0), None)
        if col is None:
            break
        # Break ratio ties by the index of the current basic variable.
        ratios = [(rows[i][-1] / rows[i][col], basis[i], i)
                  for i in range(m) if rows[i][col] > 0]
        if not ratios:
            raise ValueError("Unbounded objective")
        pivot = min(ratios)[2]
        divisor = rows[pivot][col]
        rows[pivot] = [x / divisor for x in rows[pivot]]
        for i, row in enumerate(rows):
            if i != pivot and row[col]:
                scale = row[col]
                rows[i] = [x - scale * y for x, y in zip(row, rows[pivot])]
        basis[pivot] = col

    answer = [Fraction(0)] * n
    for i, var in enumerate(basis):
        if var < n:
            answer[var] = rows[i][-1]
    return rows[-1][-1], answer
