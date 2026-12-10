"""LeetCode #704 — Binary Search (Easy)

Given a sorted list of distinct integers, return the index of target, or -1
if it isn't there.

Idea (binary search):
    Keep a window [lo, hi] that must contain the target if it exists. Look at
    the middle element: if it's too small, the target can only be to its
    right; if too big, only to its left. Each step halves the window.

Complexity:
    Time  O(log n) — the window halves every iteration.
    Space O(1).
"""


def search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


if __name__ == "__main__":
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert search([], 1) == -1
    assert search([5], 5) == 0
    assert search([1, 2, 3, 4, 5], 1) == 0
    print("All tests passed.")
