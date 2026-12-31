# Idea: for every cell, average itself and its neighbours that are inside the
# image (a 3x3 window clipped at the edges), rounding down.
# Time: O(m * n) (9 cells each), Space: O(m * n) for the result


def image_smoother(img: list[list[int]]) -> list[list[int]]:
    rows, cols = len(img), len(img[0])
    result = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            cells = [
                img[i][j]
                for i in range(max(0, r - 1), min(rows, r + 2))
                for j in range(max(0, c - 1), min(cols, c + 2))
            ]
            result[r][c] = sum(cells) // len(cells)
    return result


if __name__ == "__main__":
    assert image_smoother([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    assert image_smoother([[100, 200, 100], [200, 50, 200], [100, 200, 100]]) == [
        [137, 141, 137], [141, 138, 141], [137, 141, 137]
    ]
    assert image_smoother([[7]]) == [[7]]
    print("All tests passed.")
