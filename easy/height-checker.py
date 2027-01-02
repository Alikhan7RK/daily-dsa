# Idea: the expected line is the heights in sorted order; count the positions
# where the actual height differs from it.
# Time: O(n log n), Space: O(n)


def height_checker(heights: list[int]) -> int:
    return sum(a != b for a, b in zip(heights, sorted(heights)))


if __name__ == "__main__":
    assert height_checker([1, 1, 4, 2, 1, 3]) == 3
    assert height_checker([5, 1, 2, 3, 4]) == 5
    assert height_checker([1, 2, 3, 4, 5]) == 0
    print("All tests passed.")
