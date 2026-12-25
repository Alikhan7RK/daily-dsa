"""LeetCode #31 — Next Permutation (Medium)

Rearrange nums in place into the next permutation in lexicographic order. The
last permutation (fully descending) wraps around to the first (ascending).

Idea (find the pivot, swap, reverse the suffix):
    1. From the right, find the first index i with nums[i] < nums[i + 1].
       Everything after i is descending, so it is already the largest order
       of those values; position i is the one that has to grow.
    2. Swap nums[i] with the smallest value to its right that is still bigger
       than it. Scanning from the end finds it, because the suffix descends.
    3. Reverse the suffix so it becomes ascending, its smallest order.
    If no such i exists, the whole list is descending: reversing it gives the
    first permutation.

Complexity:
    Time  O(n) — each step is at most one pass.
    Space O(1) — in place.
"""

from itertools import permutations


def next_permutation(nums: list[int]) -> None:
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        j = len(nums) - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    lo, hi = i + 1, len(nums) - 1
    while lo < hi:
        nums[lo], nums[hi] = nums[hi], nums[lo]
        lo += 1
        hi -= 1


def after(nums):
    nums = nums[:]
    next_permutation(nums)
    return nums


if __name__ == "__main__":
    assert after([1, 2, 3]) == [1, 3, 2]
    assert after([3, 2, 1]) == [1, 2, 3]  # wraps around
    assert after([1, 1, 5]) == [1, 5, 1]
    assert after([1, 3, 2]) == [2, 1, 3]
    assert after([1]) == [1]
    # Stepping through every permutation of a list with duplicates must visit
    # them all in sorted order.
    expected = sorted(set(permutations([1, 1, 2, 3])))
    nums = list(expected[0])
    for perm in expected[1:] + expected[:1]:
        next_permutation(nums)
        assert tuple(nums) == perm, (nums, perm)
    print("All tests passed.")
