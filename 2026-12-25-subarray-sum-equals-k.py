"""LeetCode #560 — Subarray Sum Equals K (Medium)

Return how many contiguous subarrays add up to k. Values may be negative.

Idea (prefix sums with a hash map):
    The sum of nums[i:j] equals prefix[j] - prefix[i]. So a subarray ending at
    j sums to k exactly when some earlier prefix sum equals prefix[j] - k.
    Keep a count of every prefix sum seen so far (starting with 0, for
    subarrays that start at index 0) and add up the matches. A sliding window
    does not work here, because negative values mean the sum does not grow
    as the window grows.

Complexity:
    Time  O(n) — one pass with O(1) dict operations.
    Space O(n) — up to n distinct prefix sums.
"""

import random
from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    seen = defaultdict(int)
    seen[0] = 1
    total = count = 0
    for x in nums:
        total += x
        count += seen[total - k]
        seen[total] += 1
    return count


def brute_force(nums, k):
    return sum(
        1 for i in range(len(nums)) for j in range(i, len(nums)) if sum(nums[i:j + 1]) == k
    )


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2  # [1, 2] and [3]
    assert subarray_sum([1], 0) == 0
    assert subarray_sum([0, 0, 0], 0) == 6  # every subarray
    assert subarray_sum([1, -1, 0], 0) == 3  # negatives are allowed
    rng = random.Random(560)
    for _ in range(300):
        nums = [rng.randint(-3, 3) for _ in range(rng.randint(0, 10))]
        k = rng.randint(-4, 4)
        assert subarray_sum(nums, k) == brute_force(nums, k), (nums, k)
    print("All tests passed.")
