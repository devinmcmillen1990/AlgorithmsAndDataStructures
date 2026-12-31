"""Multiply matrices and raise a square matrix to a nonnegative integer power."""

from collections.abc import Sequence
from typing import TypeVar


# Integer inputs stay exact, including large Fibonacci and Tribonacci numbers.
Number = TypeVar("Number", int, float)
Matrix = Sequence[Sequence[Number]]


def _validate_matrix(matrix: Matrix[Number], name: str) -> tuple[int, int]:
    """Check the entries and return (rows, columns) for a nonempty rectangle."""
    if not isinstance(matrix, Sequence) or isinstance(matrix, (str, bytes)):
        raise TypeError(f"{name} must be a sequence of rows")
    if not matrix:
        raise ValueError(f"{name} must have at least one row")

    for i, row in enumerate(matrix):
        if not isinstance(row, Sequence) or isinstance(row, (str, bytes)):
            raise TypeError(f"{name}[{i}] must be a sequence of numbers")
        if not row:
            raise ValueError(f"{name} must have at least one column")
        if len(row) != len(matrix[0]):
            raise ValueError(f"All rows of {name} must have the same length")
        for j, value in enumerate(row):
            if type(value) not in (int, float):
                raise TypeError(f"{name}[{i}][{j}] must be an int or float")

    return len(matrix), len(matrix[0])


def multiply(A: Matrix[Number], B: Matrix[Number]) -> list[list[Number]]:
    """Return A times B. An r by p matrix times a p by c matrix gives r by c."""
    rows_a, cols_a = _validate_matrix(A, "A")
    rows_b, cols_b = _validate_matrix(B, "B")
    if cols_a != rows_b:
        raise ValueError(f"Cannot multiply shapes {rows_a}x{cols_a} and {rows_b}x{cols_b}")
    return _multiply(A, B)


def _multiply(A: Matrix[Number], B: Matrix[Number]) -> list[list[Number]]:
    """Multiply already validated matrices without modifying either input."""
    rows, shared, cols = len(A), len(B), len(B[0])
    number = type(A[0][0])
    result = [[number(0)] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            # Fix row i of A and column j of B. Sum every matching pair.
            for k in range(shared):
                result[i][j] += A[i][k] * B[k][j]
    return result


def matrix_power(matrix: Matrix[Number], n: int) -> list[list[Number]]:
    """Return matrix raised to n by squaring. Power zero gives the identity."""
    if type(n) is not int:
        raise TypeError("The exponent must be an integer")
    if n < 0:
        raise ValueError("The exponent must be nonnegative")
    size, cols = _validate_matrix(matrix, "matrix")
    if size != cols:
        raise ValueError(f"Matrix powers require a square matrix, got {size}x{cols}")

    # Start with the identity. It leaves the state unchanged for zero steps.
    number = type(matrix[0][0])
    zero, one = number(0), number(1)
    result = [[one if i == j else zero for j in range(size)] for i in range(size)]
    base = matrix

    # Every product stays square, so the loop can reuse the validated shape.
    while n > 0:
        # At the start of each pass, result times base^n is the requested power.
        if n % 2 == 1:
            result = _multiply(result, base)  # Take the unpaired factor.

        n //= 2  # Each remaining pair of factors becomes one squared factor.
        if n > 0:
            base = _multiply(base, base)
    return result
