"""LeetCode #48 — Rotate Image (Medium)

Rotate an n x n matrix by 90 degrees clockwise, in place.

Idea (transpose, then reverse each row):
    A clockwise rotation moves the value at (r, c) to (c, n - 1 - r).
    Transposing the matrix moves it to (c, r), and reversing every row then
    turns column r into n - 1 - r. Both steps only swap cells, so no second
    matrix is needed.

Complexity:
    Time  O(n^2) — each cell is touched a constant number of times.
    Space O(1) — the matrix is changed in place.
"""


def rotate(matrix: list[list[int]]) -> None:
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):  # above the diagonal, so each pair swaps once
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()


def rotated(matrix: list[list[int]]) -> list[list[int]]:
    """Rotate in place and return the matrix, to keep the asserts short."""
    rotate(matrix)
    return matrix


if __name__ == "__main__":
    assert rotated([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    assert rotated([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
    assert rotated(
        [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    ) == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
    assert rotated([[1]]) == [[1]]
    # Four quarter turns bring the matrix back.
    assert rotated(rotated(rotated(rotated([[1, 2], [3, 4]])))) == [[1, 2], [3, 4]]
    print("All tests passed.")
