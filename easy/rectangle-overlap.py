# Idea: two rectangles overlap with positive area exactly when their x ranges
# overlap and their y ranges overlap (touching edges do not count).
# Time: O(1), Space: O(1)


def is_rectangle_overlap(rec1: list[int], rec2: list[int]) -> bool:
    x1, y1, x2, y2 = rec1
    a1, b1, a2, b2 = rec2
    return min(x2, a2) > max(x1, a1) and min(y2, b2) > max(y1, b1)


if __name__ == "__main__":
    assert is_rectangle_overlap([0, 0, 2, 2], [1, 1, 3, 3]) is True
    assert is_rectangle_overlap([0, 0, 1, 1], [1, 0, 2, 1]) is False  # shared edge
    assert is_rectangle_overlap([0, 0, 1, 1], [2, 2, 3, 3]) is False
    assert is_rectangle_overlap([0, 0, 4, 4], [1, 1, 2, 2]) is True  # inside
    print("All tests passed.")
