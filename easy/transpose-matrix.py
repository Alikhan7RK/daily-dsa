# Idea: cell (r, c) moves to (c, r), so column c of the input becomes row c of
# the result. zip(*matrix) yields the columns in order.
# Time: O(m * n), Space: O(m * n) for the result


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(column) for column in zip(*matrix)]


if __name__ == "__main__":
    assert transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]  # not square
    assert transpose([[5]]) == [[5]]
    m = [[1, 2], [3, 4], [5, 6]]
    assert transpose(transpose(m)) == m
    print("All tests passed.")
