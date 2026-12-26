"""LeetCode #16 — 3Sum Closest (Medium)

Return the sum of three values from nums that is closest to target.

Idea (sort, then two pointers per first element):
    Sort the list. Fix the first value at index i, and look for the other two
    in the part after it with one pointer at each end. If the sum is too
    small, move the left pointer right to make it bigger; if too big, move the
    right pointer left. Track the closest sum seen; an exact match can be
    returned at once.

Complexity:
    Time  O(n^2) — n first values, each with a linear two-pointer scan.
    Space O(n) — for the sorted copy (O(1) if sorting in place).
"""

import random
from itertools import combinations


def three_sum_closest(nums: list[int], target: int) -> int:
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if abs(total - target) < abs(best - target):
                best = total
            if total < target:
                lo += 1
            elif total > target:
                hi -= 1
            else:
                return total
    return best


if __name__ == "__main__":
    assert three_sum_closest([-1, 2, 1, -4], 1) == 2
    assert three_sum_closest([0, 0, 0], 1) == 0
    assert three_sum_closest([1, 1, 1, 0], 100) == 3
    assert three_sum_closest([4, 0, 5, -5, 3, 3, 0, -4, -5], -2) == -2  # exact
    rng = random.Random(16)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(3, 8))]
        target = rng.randint(-25, 25)
        got = three_sum_closest(nums, target)
        best_gap = min(abs(sum(c) - target) for c in combinations(nums, 3))
        assert abs(got - target) == best_gap, (nums, target)
        assert any(sum(c) == got for c in combinations(nums, 3)), (nums, target)
    print("All tests passed.")
