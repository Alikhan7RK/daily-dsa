# Idea: sort by right end and shoot there; that bursts every balloon starting
# at or before it. A balloon starting after it needs a new arrow.
# Time: O(n log n), Space: O(n) for the sorted copy


def find_min_arrow_shots(points: list[list[int]]) -> int:
    arrows = 0
    position = float("-inf")
    for start, end in sorted(points, key=lambda p: p[1]):
        if start > position:
            arrows += 1
            position = end
    return arrows


if __name__ == "__main__":
    assert find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert find_min_arrow_shots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert find_min_arrow_shots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2  # touching counts
    assert find_min_arrow_shots([[1, 10], [2, 3], [4, 5]]) == 2
    print("All tests passed.")
