"""LeetCode #643 — Maximum Average Subarray I (Easy)

Return the largest average of any contiguous subarray of length exactly k.

Idea (fixed-size sliding sum):
    All windows have the same length, so the largest average belongs to the
    largest sum. Sum the first k values, then slide the window one step at a
    time: add the value entering on the right and subtract the one leaving on
    the left. Divide by k once at the end.

Complexity:
    Time  O(n) — each step is O(1) instead of re-summing k values.
    Space O(1).
"""

import math
import random


def find_max_average(nums: list[int], k: int) -> float:
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best / k


if __name__ == "__main__":
    assert math.isclose(find_max_average([1, 12, -5, -6, 50, 3], 4), 12.75)
    assert math.isclose(find_max_average([5], 1), 5.0)
    assert math.isclose(find_max_average([-1, -2, -3], 2), -1.5)  # all negative
    assert math.isclose(find_max_average([4, 0, 4], 3), 8 / 3)  # whole list
    rng = random.Random(643)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 12))]
        k = rng.randint(1, len(nums))
        expected = max(sum(nums[i:i + k]) for i in range(len(nums) - k + 1)) / k
        assert math.isclose(find_max_average(nums, k), expected), (nums, k)
    print("All tests passed.")
