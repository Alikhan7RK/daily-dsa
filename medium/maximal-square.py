# Idea: side[r][c] = largest all-"1" square with its bottom-right corner at
# (r, c) = 1 + min of the squares ending above, left and diagonally up-left.
# Time: O(m * n), Space: O(n) for one row


def maximal_square(matrix: list[list[str]]) -> int:
    cols = len(matrix[0])
    prev = [0] * (cols + 1)
    best = 0
    for row in matrix:
        cur = [0] * (cols + 1)
        for c in range(1, cols + 1):
            if row[c - 1] == "1":
                cur[c] = 1 + min(prev[c], cur[c - 1], prev[c - 1])
                best = max(best, cur[c])
        prev = cur
    return best * best


if __name__ == "__main__":
    grid = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
        ["1", "0", "0", "1", "0"],
    ]
    assert maximal_square(grid) == 4
    assert maximal_square([["0", "1"], ["1", "0"]]) == 1
    assert maximal_square([["0"]]) == 0
    assert maximal_square([["1"] * 3 for _ in range(3)]) == 9
    print("All tests passed.")
