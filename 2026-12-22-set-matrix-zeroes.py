"""LeetCode #73 — Set Matrix Zeroes (Medium)

If a cell of an m x n matrix is 0, set its whole row and column to 0. Do it in
place.

Idea (first row and column as markers):
    Instead of separate sets of rows and columns to clear, mark them with a 0
    in the first cell of that row and that column. Whether the first row and
    first column contained zeroes themselves is saved beforehand, since the
    markers overwrite them. Clear the inner cells by the markers, and the first
    row and column last.

Complexity:
    Time  O(m * n) — a constant number of passes over the matrix.
    Space O(1) — two flags; the markers live in the matrix itself.
"""


def set_zeroes(matrix: list[list[int]]) -> None:
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = 0 in matrix[0]
    first_col_zero = any(row[0] == 0 for row in matrix)

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0

    if first_row_zero:
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0


def zeroed(matrix: list[list[int]]) -> list[list[int]]:
    """Run set_zeroes and return the matrix, to keep the asserts short."""
    set_zeroes(matrix)
    return matrix


if __name__ == "__main__":
    assert zeroed([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    assert zeroed([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]) == [
        [0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]
    ]
    # A zero in the first column must not clear the first row.
    assert zeroed([[1, 2], [0, 3]]) == [[0, 2], [0, 0]]
    assert zeroed([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]  # nothing to clear
    assert zeroed([[1, 0, 3]]) == [[0, 0, 0]]
    print("All tests passed.")
