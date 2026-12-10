"""LeetCode #11 — Container With Most Water (Medium)

Pick two vertical lines from height[] that, with the x-axis, hold the most
water. Return that maximum area.

Idea (two pointers, move the shorter side):
    Start with the widest container (both ends). Its area is limited by the
    shorter line, and moving the taller line inward can only shrink the area,
    so always move the shorter one. Track the best area along the way.

Complexity:
    Time  O(n) — the pointers meet after at most n steps.
    Space O(1).
"""


def max_area(height: list[int]) -> int:
    i, j = 0, len(height) - 1
    best = 0
    while i < j:
        best = max(best, (j - i) * min(height[i], height[j]))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([0, 0]) == 0
    assert max_area([1, 2, 1]) == 2
    print("All tests passed.")
