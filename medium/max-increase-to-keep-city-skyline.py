# Idea: a building may rise to the smaller of its row's and column's tallest
# building without changing either skyline; add up those gains.
# Time: O(n^2), Space: O(n)


def max_increase_keeping_skyline(grid: list[list[int]]) -> int:
    row_max = [max(row) for row in grid]
    col_max = [max(col) for col in zip(*grid)]
    return sum(
        min(row_max[r], col_max[c]) - h
        for r, row in enumerate(grid)
        for c, h in enumerate(row)
    )


if __name__ == "__main__":
    grid = [[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]]
    assert max_increase_keeping_skyline(grid) == 35
    assert max_increase_keeping_skyline([[0, 0, 0], [0, 0, 0], [0, 0, 0]]) == 0
    assert max_increase_keeping_skyline([[5]]) == 0
    print("All tests passed.")
