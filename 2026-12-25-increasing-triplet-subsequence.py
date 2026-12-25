"""LeetCode #334 — Increasing Triplet Subsequence (Medium)

Return True if there are indices i < j < k with nums[i] < nums[j] < nums[k].

Idea (keep the two smallest ends):
    Keep first = the smallest value seen so far, and second = the smallest
    value that has some smaller value before it (the end of the best pair so
    far). A value larger than second completes a triplet. Otherwise it lowers
    first or second, which only makes a later triplet easier. Lowering first
    after second was set is fine: second still has its own smaller value
    earlier in the list.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""

import random
from itertools import combinations


def increasing_triplet(nums: list[int]) -> bool:
    first = second = float("inf")
    for x in nums:
        if x <= first:
            first = x
        elif x <= second:
            second = x
        else:
            return True
    return False


if __name__ == "__main__":
    assert increasing_triplet([1, 2, 3, 4, 5]) is True
    assert increasing_triplet([5, 4, 3, 2, 1]) is False
    assert increasing_triplet([2, 1, 5, 0, 4, 6]) is True  # 0 replaces 1 later
    assert increasing_triplet([1, 1, 1]) is False  # must be strictly increasing
    assert increasing_triplet([20, 100, 10, 12, 5, 13]) is True  # 10, 12, 13
    rng = random.Random(334)
    for _ in range(500):
        nums = [rng.randint(0, 6) for _ in range(rng.randint(0, 8))]
        expected = any(a < b < c for a, b, c in combinations(nums, 3))
        assert increasing_triplet(nums) is expected, nums
    print("All tests passed.")
