"""LeetCode #46 — Permutations (Medium)

Return every ordering of a list of distinct integers, in any order.

Idea (fill positions by swapping):
    Build the permutation from left to right. For position i, try each number
    that is not placed yet by swapping it into i, then fill position i + 1 the
    same way. Swapping back afterwards restores the list for the next choice,
    and no separate "used" set is needed.

Complexity:
    Time  O(n * n!) — n! permutations, each copied in O(n).
    Space O(n) — recursion depth and working copy, excluding the output.
"""


def permute(nums: list[int]) -> list[list[int]]:
    result, nums = [], nums[:]  # work on a copy, leave the input alone

    def fill(i: int) -> None:
        if i == len(nums):
            result.append(nums[:])
            return
        for j in range(i, len(nums)):
            nums[i], nums[j] = nums[j], nums[i]
            fill(i + 1)
            nums[i], nums[j] = nums[j], nums[i]

    fill(0)
    return result


if __name__ == "__main__":
    assert sorted(permute([1, 2, 3])) == [
        [1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]
    ]
    assert sorted(permute([0, 1])) == [[0, 1], [1, 0]]
    assert permute([1]) == [[1]]
    assert permute([]) == [[]]
    # 5 numbers give 5! = 120 orderings, all different.
    assert len({tuple(p) for p in permute([1, 2, 3, 4, 5])}) == 120
    print("All tests passed.")
