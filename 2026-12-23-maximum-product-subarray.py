"""LeetCode #152 — Maximum Product Subarray (Medium)

Return the largest product of a non-empty contiguous subarray.

Idea (track the max and min product):
    For sums, the best subarray ending here only needs the best one ending at
    the previous index. Products are trickier: a negative number turns the
    smallest (most negative) product into the largest. So keep both the max
    and the min product ending at each index; a negative number swaps their
    roles. Starting fresh at x is also an option, which handles zeros.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""

import random


def max_product(nums: list[int]) -> int:
    best = cur_max = cur_min = nums[0]
    for x in nums[1:]:
        if x < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(x, cur_max * x)
        cur_min = min(x, cur_min * x)
        best = max(best, cur_max)
    return best


def brute_force(nums):
    best = nums[0]
    for i in range(len(nums)):
        product = 1
        for j in range(i, len(nums)):
            product *= nums[j]
            best = max(best, product)
    return best


if __name__ == "__main__":
    assert max_product([2, 3, -2, 4]) == 6
    assert max_product([-2, 0, -1]) == 0
    assert max_product([-2]) == -2
    assert max_product([-2, 3, -4]) == 24  # two negatives make a positive
    assert max_product([-1, -3, -10, 0, 60]) == 60
    rng = random.Random(152)
    for _ in range(300):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 8))]
        assert max_product(nums) == brute_force(nums), nums
    print("All tests passed.")
