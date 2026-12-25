"""LeetCode #40 — Combination Sum II (Medium)

Return every unique combination of candidates that adds up to target. Each
candidate may be used once, and candidates may contain duplicates.

Idea (sort, skip duplicates, use each number once):
    Sort the candidates, then backtrack. After choosing candidates[i], the
    next choices start at i + 1, so no number is reused. Within one loop, skip
    a value equal to the one just tried, otherwise the two equal values would
    produce the same combinations twice. Because the list is sorted, once a
    value is larger than what remains, every later value is too: stop.

Complexity:
    Time  O(2^n * n) — in the worst case every subset is explored and copied.
    Space O(n) — recursion depth and the current path, not counting output.
"""


def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    result = []

    def backtrack(start, remaining, path):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i + 1, remaining - candidates[i], path)
            path.pop()

    backtrack(0, target, [])
    return result


if __name__ == "__main__":
    assert sorted(combination_sum2([10, 1, 2, 7, 6, 1, 5], 8)) == [
        [1, 1, 6], [1, 2, 5], [1, 7], [2, 6]
    ]
    assert sorted(combination_sum2([2, 5, 2, 1, 2], 5)) == [[1, 2, 2], [5]]
    assert combination_sum2([1], 2) == []  # 1 cannot be used twice
    assert combination_sum2([3], 3) == [[3]]
    assert combination_sum2([1, 1, 1], 2) == [[1, 1]]  # only one [1, 1]
    print("All tests passed.")
