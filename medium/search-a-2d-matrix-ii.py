# Idea: start at the top-right corner: if it is too big, the whole column is
# too big (move left); if too small, the whole row is too small (move down).
# Time: O(m + n), Space: O(1)


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        value = matrix[r][c]
        if value == target:
            return True
        if value > target:
            c -= 1
        else:
            r += 1
    return False


if __name__ == "__main__":
    m = [
        [1, 4, 7, 11, 15],
        [2, 5, 8, 12, 19],
        [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24],
        [18, 21, 23, 26, 30],
    ]
    assert search_matrix(m, 5) is True
    assert search_matrix(m, 20) is False
    assert search_matrix([[-5]], -5) is True
    values = {v for row in m for v in row}
    for t in range(0, 33):
        assert search_matrix(m, t) == (t in values), t
    print("All tests passed.")
