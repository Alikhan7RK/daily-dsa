"""LeetCode #54 — Spiral Matrix (Medium)

Return all values of an m x n matrix in spiral order: right along the top row,
down the last column, left along the bottom row, up the first column, and so on
inwards.

Idea (shrinking boundaries):
    Keep four boundaries around the part not visited yet. Walk along one side,
    then move that boundary inwards by one. After the top row and right column,
    check that a row or a column is still left, otherwise a single remaining
    line would be read twice.

Complexity:
    Time  O(m * n) — every cell is read once.
    Space O(1) — four boundaries, not counting the output.
"""


def spiral_order(matrix: list[list[int]]) -> list[int]:
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result


if __name__ == "__main__":
    assert spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [
        1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7
    ]
    assert spiral_order([[1, 2, 3]]) == [1, 2, 3]  # single row
    assert spiral_order([[1], [2], [3]]) == [1, 2, 3]  # single column
    assert spiral_order([[7]]) == [7]
    print("All tests passed.")
