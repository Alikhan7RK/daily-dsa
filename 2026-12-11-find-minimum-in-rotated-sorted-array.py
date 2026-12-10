"""LeetCode #153 — Find Minimum in Rotated Sorted Array (Medium)

A sorted list of unique values was rotated some number of times. Return its
minimum in O(log n).

Idea (binary search against the right end):
    Compare the middle value with the last value. If the middle is larger,
    the rotation point (the minimum) must be to the right of mid; otherwise
    mid itself could be the minimum, so keep it and search left. The window
    shrinks until one element is left.

Complexity:
    Time  O(log n).
    Space O(1).
"""


def find_min(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


if __name__ == "__main__":
    assert find_min([3, 4, 5, 1, 2]) == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min([11, 13, 15, 17]) == 11
    assert find_min([1]) == 1
    assert find_min([2, 1]) == 1
    print("All tests passed.")
