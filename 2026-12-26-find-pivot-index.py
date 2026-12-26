"""LeetCode #724 — Find Pivot Index (Easy)

Return the leftmost index where the sum of the values to its left equals the
sum of the values to its right, or -1 if there is none.

Idea (running left sum against the total):
    With the total known, the right-hand sum at index i is
    total - left - nums[i]. Walk left to right keeping the left sum; the first
    index where left == total - left - nums[i] is the answer.

Complexity:
    Time  O(n) — one pass for the total, one for the scan.
    Space O(1).
"""

import random


def pivot_index(nums: list[int]) -> int:
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1


def brute_force(nums):
    for i in range(len(nums)):
        if sum(nums[:i]) == sum(nums[i + 1:]):
            return i
    return -1


if __name__ == "__main__":
    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
    assert pivot_index([1, 2, 3]) == -1
    assert pivot_index([2, 1, -1]) == 0  # empty left side sums to 0
    assert pivot_index([0]) == 0
    assert pivot_index([-1, -1, 0, 1, 1, 0]) == 5
    rng = random.Random(724)
    for _ in range(500):
        nums = [rng.randint(-3, 3) for _ in range(rng.randint(1, 8))]
        assert pivot_index(nums) == brute_force(nums), nums
    print("All tests passed.")
