"""LeetCode #59 — Spiral Matrix II (Medium)

Return an n x n matrix filled with 1..n^2 in spiral order, starting at the
top-left and going clockwise.

Idea (walk and turn at the edge):
    Walk through the matrix writing 1, 2, 3, ... Move in the current
    direction (right, down, left, up, in that order) and turn clockwise
    whenever the next cell would be outside the matrix or already filled. The
    zeros of the empty matrix mark the cells not written yet.

Complexity:
    Time  O(n^2) — each cell once.
    Space O(1) — apart from the returned matrix.
"""


def generate_matrix(n: int) -> list[list[int]]:
    matrix = [[0] * n for _ in range(n)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    r = c = d = 0
    for value in range(1, n * n + 1):
        matrix[r][c] = value
        dr, dc = directions[d]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n and matrix[nr][nc] == 0):
            d = (d + 1) % 4
            dr, dc = directions[d]
            nr, nc = r + dr, c + dc
        r, c = nr, nc
    return matrix


if __name__ == "__main__":
    assert generate_matrix(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    assert generate_matrix(1) == [[1]]
    assert generate_matrix(2) == [[1, 2], [4, 3]]
    assert generate_matrix(4) == [
        [1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]
    ]
    for n in range(1, 10):
        cells = sorted(v for row in generate_matrix(n) for v in row)
        assert cells == list(range(1, n * n + 1)), n
    print("All tests passed.")
