"""LeetCode #300 — Longest Increasing Subsequence (Medium)

Return the length of the longest strictly increasing subsequence. Its elements
keep their order but do not have to be adjacent.

Idea (smallest tail for each length):
    Let tails[k] be the smallest value that can end an increasing subsequence
    of length k + 1. This list is always sorted, so binary search finds the
    first tail that is not smaller than the current number. Replace that tail,
    or append the number if it is larger than all of them. The length of tails
    is the answer, although tails itself may not be a real subsequence.

Complexity:
    Time  O(n log n) — one binary search per number.
    Space O(n) — the tails list.
"""

from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    tails = []
    for num in nums:
        i = bisect_left(tails, num)
        if i == len(tails):
            tails.append(num)
        else:
            tails[i] = num
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2, 3, 7, 18
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7]) == 1  # strictly increasing only
    assert length_of_lis([5, 4, 3, 2, 1]) == 1
    assert length_of_lis([]) == 0
    print("All tests passed.")
