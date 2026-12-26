"""LeetCode #47 — Permutations II (Medium)

Return all distinct permutations of a list that may contain duplicates.

Idea (backtracking, sort and skip repeated choices):
    Sort the list so equal values sit together, and build permutations one
    position at a time, marking used indices. Two equal values would produce
    the same permutations, so only allow a duplicate value at a position if
    its earlier twin is already used. That fixes the order in which equal
    values are placed, and every distinct permutation appears once.

Complexity:
    Time  O(n! * n) — in the worst case (all distinct) every permutation is
          built and copied.
    Space O(n) — recursion depth, the path and the used flags.
"""

from itertools import permutations


def permute_unique(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    used = [False] * len(nums)
    result, path = [], []

    def backtrack():
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(x)
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result


if __name__ == "__main__":
    assert permute_unique([1, 1, 2]) == [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    assert len(permute_unique([1, 2, 3])) == 6
    assert permute_unique([1, 1, 1]) == [[1, 1, 1]]
    for nums in ([3, 3, 0, 3], [1, 2, 2, 3, 3], [2, 1, 2, 1]):
        expected = sorted(set(permutations(nums)))
        assert [tuple(p) for p in permute_unique(nums)] == expected, nums
    print("All tests passed.")
