"""LeetCode #35 — Search Insert Position (Easy)

Given a sorted list of distinct integers, return the index of target, or the
index where it would be inserted to keep the list sorted.

Idea (lower-bound binary search):
    Both answers are the same thing: the first index whose value is >= target.
    Keep a half-open range [lo, hi). If nums[mid] < target, the answer is to
    the right of mid; otherwise mid itself could be the answer, so keep it.
    When the range is empty, lo is the answer (len(nums) if every value is
    smaller).

Complexity:
    Time  O(log n) — the range halves each step.
    Space O(1).
"""


def search_insert(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    assert search_insert([1, 3, 5, 6], 5) == 2  # found
    assert search_insert([1, 3, 5, 6], 2) == 1  # goes in the middle
    assert search_insert([1, 3, 5, 6], 7) == 4  # goes at the end
    assert search_insert([1, 3, 5, 6], 0) == 0  # goes at the start
    assert search_insert([1], 1) == 0
    assert search_insert([], 3) == 0
    print("All tests passed.")
