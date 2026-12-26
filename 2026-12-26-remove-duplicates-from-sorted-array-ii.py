"""LeetCode #80 — Remove Duplicates from Sorted Array II (Medium)

In a sorted list, keep each value at most twice, in place. Return k, the
number of kept values; they must be in nums[:k].

Idea (compare with the value two slots back):
    Keep a write index k. A value may be kept if fewer than two values have
    been written, or if it differs from nums[k - 2]: since the list is sorted,
    equal to nums[k - 2] would mean it is already kept twice. The same idea
    with "k - 1" keeps each value once.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — in place.
"""

import random
from itertools import groupby


def remove_duplicates(nums: list[int]) -> int:
    k = 0
    for x in nums:
        if k < 2 or x != nums[k - 2]:
            nums[k] = x
            k += 1
    return k


if __name__ == "__main__":
    nums = [1, 1, 1, 2, 2, 3]
    k = remove_duplicates(nums)
    assert (k, nums[:k]) == (5, [1, 1, 2, 2, 3])
    nums = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k = remove_duplicates(nums)
    assert (k, nums[:k]) == (7, [0, 0, 1, 1, 2, 3, 3])
    nums = []
    assert remove_duplicates(nums) == 0
    rng = random.Random(80)
    for _ in range(300):
        nums = sorted(rng.randint(0, 4) for _ in range(rng.randint(0, 12)))
        expected = [v for v, g in groupby(nums) for v in [v] * min(2, len(list(g)))]
        k = remove_duplicates(nums)
        assert nums[:k] == expected, expected
    print("All tests passed.")
