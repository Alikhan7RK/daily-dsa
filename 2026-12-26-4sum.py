"""LeetCode #18 — 4Sum (Medium)

Return all unique quadruplets [a, b, c, d] of values from nums that add up
to target.

Idea (two fixed values plus two pointers):
    Sort the list. Fix the first value (index i) and the second (index j > i),
    then find pairs in the rest with two pointers moving inward, as in 3Sum.
    Skip a value equal to the previous one at every level, so each quadruplet
    is produced only once.

Complexity:
    Time  O(n^3) — n^2 pairs of fixed values, each with a linear scan.
    Space O(n) — for the sorted copy, not counting output.
"""

import random
from itertools import combinations


def four_sum(nums: list[int], target: int) -> list[list[int]]:
    nums = sorted(nums)
    n = len(nums)
    result = []
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            lo, hi = j + 1, n - 1
            while lo < hi:
                total = nums[i] + nums[j] + nums[lo] + nums[hi]
                if total < target:
                    lo += 1
                elif total > target:
                    hi -= 1
                else:
                    result.append([nums[i], nums[j], nums[lo], nums[hi]])
                    lo += 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    hi -= 1
    return result


if __name__ == "__main__":
    assert sorted(four_sum([1, 0, -1, 0, -2, 2], 0)) == [
        [-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]
    ]
    assert four_sum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]  # only once
    assert four_sum([1, 2, 3], 6) == []  # fewer than four values
    rng = random.Random(18)
    for _ in range(300):
        nums = [rng.randint(-4, 4) for _ in range(rng.randint(0, 9))]
        target = rng.randint(-6, 6)
        expected = sorted({tuple(sorted(c)) for c in combinations(nums, 4) if sum(c) == target})
        assert sorted(map(tuple, four_sum(nums, target))) == expected, (nums, target)
    print("All tests passed.")
