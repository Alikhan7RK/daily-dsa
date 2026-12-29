# Idea: add mat[i][i] and mat[i][n - 1 - i] for every row; for odd n the
# centre cell lies on both diagonals, so subtract it once.
# Time: O(n), Space: O(1)


def diagonal_sum(mat: list[list[int]]) -> int:
    n = len(mat)
    total = sum(mat[i][i] + mat[i][n - 1 - i] for i in range(n))
    if n % 2:
        total -= mat[n // 2][n // 2]
    return total


if __name__ == "__main__":
    assert diagonal_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 25
    assert diagonal_sum([[1, 1, 1, 1]] * 4) == 8
    assert diagonal_sum([[5]]) == 5
    assert diagonal_sum([[1, 2], [3, 4]]) == 10
    print("All tests passed.")
