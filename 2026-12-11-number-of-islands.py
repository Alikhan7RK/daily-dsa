"""LeetCode #200 — Number of Islands (Medium)

Given a grid of "1" (land) and "0" (water), count the islands: groups of land
cells connected horizontally or vertically.

Idea (DFS flood fill):
    Scan every cell. When you find land that hasn't been visited, that's a new
    island: count it, then flood-fill from it with an explicit stack, marking
    every connected land cell as visited so it isn't counted again. An
    explicit stack avoids Python's recursion limit on big grids.

Complexity:
    Time  O(m * n) — each cell is visited a constant number of times.
    Space O(m * n) — the visited set and stack in the worst case.
"""


def num_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or (r, c) in seen:
                continue
            islands += 1
            seen.add((r, c))
            stack = [(r, c)]
            while stack:
                x, y = stack.pop()
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == "1" and (nx, ny) not in seen:
                        seen.add((nx, ny))
                        stack.append((nx, ny))
    return islands


def grid(*rows):
    return [list(row) for row in rows]


if __name__ == "__main__":
    assert num_islands(grid("11110", "11010", "11000", "00000")) == 1
    assert num_islands(grid("11000", "11000", "00100", "00011")) == 3
    assert num_islands(grid("000", "000")) == 0
    assert num_islands([]) == 0
    assert num_islands(grid("101", "010", "101")) == 5  # diagonals don't connect
    print("All tests passed.")
