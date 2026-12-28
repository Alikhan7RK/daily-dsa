# Idea: go from the bottom row up: the best path from a cell is its value plus
# the cheaper of the two cells below it. The top cell then holds the answer.
# Time: O(n^2), Space: O(n) for one row


def minimum_total(triangle: list[list[int]]) -> int:
    best = triangle[-1][:]
    for row in reversed(triangle[:-1]):
        for i, value in enumerate(row):
            best[i] = value + min(best[i], best[i + 1])
    return best[0]


if __name__ == "__main__":
    assert minimum_total([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11  # 2+3+5+1
    assert minimum_total([[-10]]) == -10
    assert minimum_total([[1], [2, 3]]) == 3
    assert minimum_total([[-1], [2, 3], [1, -1, -3]]) == -1
    print("All tests passed.")
