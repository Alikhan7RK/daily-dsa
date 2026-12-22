"""LeetCode #33 — Search in Rotated Sorted Array (Medium)

A sorted array of distinct numbers was rotated at an unknown point. Return the
index of target, or -1 if it is absent, in O(log n) time.

Idea (binary search on the sorted half):
    Cutting a rotated array in the middle always leaves at least one half fully
    sorted, and comparing nums[lo] with nums[mid] tells which one. In the sorted
    half, its two end values show whether target can be there. Continue in that
    half if it can, otherwise in the other one.

Complexity:
    Time  O(log n) — the range halves at every step.
    Space O(1) — a few indices.
"""


def search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:  # left half is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # right half is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


if __name__ == "__main__":
    rotated = [4, 5, 6, 7, 0, 1, 2]
    assert [search(rotated, x) for x in rotated] == list(range(7))
    assert search(rotated, 3) == -1
    assert search([1, 2, 3, 4, 5], 4) == 3  # not rotated at all
    assert search([3, 1], 1) == 1
    assert search([1], 0) == -1
    print("All tests passed.")
