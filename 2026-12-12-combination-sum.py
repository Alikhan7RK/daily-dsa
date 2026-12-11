"""LeetCode #39 — Combination Sum (Medium)

Given distinct positive candidates, return all unique combinations that add up
to target. Each candidate may be used any number of times.

Idea (backtracking in sorted order):
    Build combinations in non-decreasing order: after picking a candidate,
    only that one or later ones may follow. This way the same numbers in a
    different order are never produced. With the candidates sorted, the loop
    can stop at the first one larger than what remains.

Complexity:
    Time  O(n^(t/m + 1)) — upper bound; t = target, m = smallest candidate.
    Space O(n + t/m) — sorted copy, plus the longest combination and
          recursion depth, excluding the output.
"""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    result, chosen = [], []

    def extend(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(chosen[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break  # every later candidate is too large as well
            chosen.append(candidates[i])
            extend(i, remaining - candidates[i])  # i, not i + 1: reuse is allowed
            chosen.pop()

    extend(0, target)
    return result


if __name__ == "__main__":
    assert sorted(combination_sum([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]
    assert sorted(combination_sum([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert combination_sum([2], 1) == []
    assert combination_sum([3], 9) == [[3, 3, 3]]
    assert sorted(combination_sum([7, 3, 2], 7)) == [[2, 2, 3], [7]]  # unsorted input
    print("All tests passed.")
