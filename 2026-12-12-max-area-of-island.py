"""LeetCode #695 — Max Area of Island (Medium)

In a grid of 0s (water) and 1s (land), return the number of cells in the
largest island. Cells connect horizontally and vertically.

Idea (flood fill that counts cells):
    Scan the grid. On reaching land that has not been visited, explore its
    whole island with a stack and count the cells. A cell is marked as visited
    when it is pushed, so it is counted only once. Keep the largest count.

Complexity:
    Time  O(m * n) — each cell is pushed at most once.
    Space O(m * n) — the visited set and the stack.
"""


def max_area_of_island(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    seen = set()
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0 or (r, c) in seen:
                continue
            area, stack = 0, [(r, c)]
            seen.add((r, c))
            while stack:
                x, y = stack.pop()
                area += 1
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and grid[nx][ny] == 1
                        and (nx, ny) not in seen
                    ):
                        seen.add((nx, ny))
                        stack.append((nx, ny))
            best = max(best, area)
    return best


if __name__ == "__main__":
    assert max_area_of_island([[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 1]]) == 6
    assert max_area_of_island([[0, 0, 0]]) == 0
    assert max_area_of_island([[1]]) == 1
    assert max_area_of_island([[1, 0], [0, 1]]) == 1  # diagonals do not connect
    # One big island, deep enough to be a problem for a recursive flood fill.
    assert max_area_of_island([[1] * 100 for _ in range(100)]) == 10_000
    print("All tests passed.")
