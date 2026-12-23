"""LeetCode #90 — Subsets II (Medium)

Return all subsets of nums, which may contain duplicates, without returning
the same subset twice.

Idea (sort and skip duplicates):
    Sort first so equal values sit next to each other. Backtrack as in plain
    Subsets: every path is recorded, then extended with each later element.
    The only change: within one loop, skip a value equal to the one just
    tried (i > start and nums[i] == nums[i - 1]). Picking either of two equal
    values at the same position would build the same subsets twice.

Complexity:
    Time  O(n * 2^n) — up to 2^n subsets, each copied in O(n).
    Space O(n) — recursion depth and the current path, not counting output.
"""


def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    result = []

    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result


def normalized(subsets):
    return sorted(subsets)


if __name__ == "__main__":
    assert normalized(subsets_with_dup([1, 2, 2])) == normalized(
        [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    )
    assert normalized(subsets_with_dup([0])) == [[], [0]]
    assert normalized(subsets_with_dup([2, 2, 2])) == [[], [2], [2, 2], [2, 2, 2]]
    assert len(subsets_with_dup([1, 2, 3])) == 8  # no duplicates: all 2^3
    assert len(subsets_with_dup([4, 4, 4, 1, 4])) == 10  # (4 + 1) * 2
    print("All tests passed.")
