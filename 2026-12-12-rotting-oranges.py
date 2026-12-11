"""LeetCode #994 — Rotting Oranges (Medium)

In a grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute,
fresh oranges next to a rotten one (4 directions) rot too. Return the minutes
until no fresh orange is left, or -1 if some can never rot.

Idea (BFS from all rotten oranges at once):
    Put every rotten orange in the queue at the start. Each BFS round is one
    minute: everything in the queue rots its fresh neighbours, which form the
    next round. Count the fresh oranges and stop when there are none left. If
    the queue empties first, the remaining ones are unreachable.

Complexity:
    Time  O(m * n) — each cell enters the queue at most once.
    Space O(m * n) — the working copy of the grid and the queue.
"""

from collections import deque


def oranges_rotting(grid: list[list[int]]) -> int:
    grid = [row[:] for row in grid]  # work on a copy, leave the input alone
    rows, cols = len(grid), len(grid[0])
    queue, fresh = deque(), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    minutes = 0
    while queue and fresh:
        minutes += 1
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
    return -1 if fresh else minutes


if __name__ == "__main__":
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1  # corner is cut off
    assert oranges_rotting([[0, 2]]) == 0  # nothing fresh to begin with
    assert oranges_rotting([[1]]) == -1  # nothing rotten to begin with
    assert oranges_rotting([[2, 1, 1, 1, 2]]) == 2  # rot spreads from both ends
    print("All tests passed.")
