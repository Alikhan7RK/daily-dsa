"""LeetCode #78 — Subsets (Medium)

Return all subsets of a list of unique integers, in any order, without
repeating a subset.

Idea (include or skip each number):
    Go through the numbers one at a time and make a choice for each: leave it
    out or put it in. After the last number, the current selection is one
    complete subset. Undoing the "put it in" choice before returning lets a
    single list be reused for every branch.

Complexity:
    Time  O(n * 2^n) — 2^n subsets, each copied in up to O(n).
    Space O(n) — recursion depth and current selection, excluding the output.
"""


def subsets(nums: list[int]) -> list[list[int]]:
    result, chosen = [], []

    def choose(i: int) -> None:
        if i == len(nums):
            result.append(chosen[:])
            return
        choose(i + 1)  # skip nums[i]
        chosen.append(nums[i])
        choose(i + 1)  # include nums[i]
        chosen.pop()

    choose(0)
    return result


if __name__ == "__main__":
    assert sorted(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert sorted(subsets([0])) == [[], [0]]
    assert subsets([]) == [[]]
    assert sorted(subsets([-1, 5])) == [[], [-1], [-1, 5], [5]]
    # 10 numbers give 2^10 subsets, all different.
    assert len({tuple(s) for s in subsets(list(range(10)))}) == 1024
    print("All tests passed.")
