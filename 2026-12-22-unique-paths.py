"""LeetCode #62 — Unique Paths (Medium)

A robot starts in the top-left cell of an m x n grid and moves only right or
down. Return the number of different paths to the bottom-right cell.

Idea (DP with one row):
    A cell is entered either from above or from the left, so its path count is
    the sum of those two counts. The cells of the first row have one path each.
    Going row by row, a single array is enough: before the update row[c] holds
    the count from above, and row[c - 1] is already the new count on the left.

Complexity:
    Time  O(m * n) — each cell is computed once.
    Space O(n) — one row of counts.
"""


def unique_paths(m: int, n: int) -> int:
    row = [1] * n
    for _ in range(m - 1):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3
    assert unique_paths(1, 1) == 1
    assert unique_paths(1, 10) == unique_paths(10, 1) == 1  # one straight line
    assert unique_paths(10, 10) == 48620  # C(18, 9)
    print("All tests passed.")
