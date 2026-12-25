"""LeetCode #162 — Find Peak Element (Medium)

Return the index of any peak: an element strictly greater than its
neighbours. Values outside the list count as minus infinity, and neighbours
are never equal. Must run in O(log n).

Idea (binary search toward the uphill side):
    Compare nums[mid] with nums[mid + 1]. If the right side is higher, walking
    right keeps going up until it either peaks or reaches the end (which also
    counts as a peak), so a peak exists after mid. Otherwise a peak exists at
    mid or to its left. Keep the half that is guaranteed to contain a peak.

Complexity:
    Time  O(log n) — the range halves each step.
    Space O(1).
"""

import random


def find_peak_element(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo


def is_peak(nums, i):
    left = nums[i - 1] if i > 0 else float("-inf")
    right = nums[i + 1] if i + 1 < len(nums) else float("-inf")
    return left < nums[i] > right


if __name__ == "__main__":
    assert find_peak_element([1, 2, 3, 1]) == 2
    assert find_peak_element([1, 2, 1, 3, 5, 6, 4]) in (1, 5)
    assert find_peak_element([1]) == 0
    assert find_peak_element([3, 2, 1]) == 0  # peak at the start
    assert find_peak_element([1, 2, 3]) == 2  # peak at the end
    rng = random.Random(162)
    for _ in range(500):
        nums = [rng.randint(0, 9)]
        for _ in range(rng.randint(0, 10)):
            nums.append(rng.choice([v for v in range(10) if v != nums[-1]]))
        assert is_peak(nums, find_peak_element(nums)), nums
    print("All tests passed.")
