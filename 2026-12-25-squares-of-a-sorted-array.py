"""LeetCode #977 — Squares of a Sorted Array (Easy)

Given a sorted list (possibly with negatives), return the squares of its
values in sorted order.

Idea (two pointers from both ends):
    The largest square comes from one of the two ends: the most negative value
    or the largest positive one. Compare the absolute values at both ends, put
    the bigger square in the last free slot of the result, and move that end
    inward. Filling from the back gives sorted order without a sort.

Complexity:
    Time  O(n) — one pass instead of O(n log n) for sorting.
    Space O(1) — apart from the returned list.
"""

import random


def sorted_squares(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [0] * n
    lo, hi = 0, n - 1
    for k in range(n - 1, -1, -1):
        if abs(nums[lo]) > abs(nums[hi]):
            result[k] = nums[lo] * nums[lo]
            lo += 1
        else:
            result[k] = nums[hi] * nums[hi]
            hi -= 1
    return result


if __name__ == "__main__":
    assert sorted_squares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert sorted_squares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    assert sorted_squares([-5]) == [25]
    assert sorted_squares([]) == []
    rng = random.Random(977)
    for _ in range(300):
        nums = sorted(rng.randint(-20, 20) for _ in range(rng.randint(0, 10)))
        assert sorted_squares(nums) == sorted(x * x for x in nums), nums
    print("All tests passed.")
