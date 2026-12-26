"""LeetCode #63 — Unique Paths II (Medium)

Count the paths from the top-left to the bottom-right of a grid, moving only
right or down, where cells marked 1 are obstacles.

Idea (path counts row by row, zero on obstacles):
    The number of ways into a cell is the ways into the cell above plus the
    ways into the cell to its left; an obstacle cell has zero ways. Keep one
    row of counts: before updating, ways[c] still holds the count from the
    row above, and ways[c - 1] already holds the cell to the left.

Complexity:
    Time  O(m * n) — each cell once.
    Space O(n) — one row of counts.
"""


def unique_paths_with_obstacles(grid: list[list[int]]) -> int:
    ways = [0] * len(grid[0])
    ways[0] = 1
    for row in grid:
        for c, cell in enumerate(row):
            if cell == 1:
                ways[c] = 0
            elif c > 0:
                ways[c] += ways[c - 1]
    return ways[-1]


if __name__ == "__main__":
    assert unique_paths_with_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert unique_paths_with_obstacles([[0, 1], [0, 0]]) == 1
    assert unique_paths_with_obstacles([[1]]) == 0  # blocked start
    assert unique_paths_with_obstacles([[0, 0], [0, 1]]) == 0  # blocked end
    assert unique_paths_with_obstacles([[0] * 3 for _ in range(3)]) == 6  # no obstacles
    assert unique_paths_with_obstacles([[0, 1, 0, 0]]) == 0  # one row, blocked
    print("All tests passed.")
