"""LeetCode #64 — Minimum Path Sum (Medium)

Moving only right or down from the top-left to the bottom-right cell, return
the smallest possible sum of the numbers on the path.

Idea (DP row by row):
    The best path into a cell comes from the cell above or the cell to the
    left, whichever is cheaper, plus the cell itself. Process the grid row by
    row and keep one row of best sums: before updating, best[c] still holds
    the value from the row above, and best[c - 1] already holds the value to
    the left in the current row.

Complexity:
    Time  O(m * n) — each cell once.
    Space O(n) — one row of sums.
"""


def min_path_sum(grid: list[list[int]]) -> int:
    best = [float("inf")] * len(grid[0])
    best[0] = 0
    for row in grid:
        best[0] += row[0]
        for c in range(1, len(row)):
            best[c] = min(best[c], best[c - 1]) + row[c]
    return best[-1]


if __name__ == "__main__":
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7  # 1-3-1-1-1
    assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    assert min_path_sum([[5]]) == 5
    assert min_path_sum([[1], [2], [3]]) == 6  # one column
    assert min_path_sum([[1, 2, 3]]) == 6  # one row
    print("All tests passed.")
