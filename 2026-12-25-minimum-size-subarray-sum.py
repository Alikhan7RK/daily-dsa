"""LeetCode #209 — Minimum Size Subarray Sum (Medium)

Given positive integers nums and a target, return the length of the
shortest contiguous subarray whose sum is at least target, or 0 if none is.

Idea (shrink the window while the sum is enough):
    All values are positive, so growing a window only raises its sum and
    shrinking it only lowers it. Extend the window to the right one element at
    a time. Whenever the sum reaches target, record the length and shrink from
    the left while the sum stays at least target. Each element enters and
    leaves the window once.

Complexity:
    Time  O(n) — both window ends only move forward.
    Space O(1).
"""

import random


def min_sub_array_len(target: int, nums: list[int]) -> int:
    best = len(nums) + 1
    total = left = 0
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return best if best <= len(nums) else 0


def brute_force(target, nums):
    lengths = [
        j - i + 1
        for i in range(len(nums))
        for j in range(i, len(nums))
        if sum(nums[i:j + 1]) >= target
    ]
    return min(lengths, default=0)


if __name__ == "__main__":
    assert min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2  # [4, 3]
    assert min_sub_array_len(4, [1, 4, 4]) == 1
    assert min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0  # never enough
    assert min_sub_array_len(15, [1, 2, 3, 4, 5]) == 5  # the whole list
    rng = random.Random(209)
    for _ in range(300):
        nums = [rng.randint(1, 6) for _ in range(rng.randint(0, 10))]
        target = rng.randint(1, 25)
        assert min_sub_array_len(target, nums) == brute_force(target, nums), (target, nums)
    print("All tests passed.")
