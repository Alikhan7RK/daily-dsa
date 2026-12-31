# Idea: every diagonal is constant exactly when each cell equals the cell up
# and to the left of it, so compare those pairs.
# Time: O(m * n), Space: O(1)


def is_toeplitz_matrix(matrix: list[list[int]]) -> bool:
    return all(
        matrix[r][c] == matrix[r - 1][c - 1]
        for r in range(1, len(matrix))
        for c in range(1, len(matrix[0]))
    )


if __name__ == "__main__":
    assert is_toeplitz_matrix([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]) is True
    assert is_toeplitz_matrix([[1, 2], [2, 2]]) is False
    assert is_toeplitz_matrix([[5]]) is True
    assert is_toeplitz_matrix([[1, 2, 3]]) is True  # one row
    print("All tests passed.")
