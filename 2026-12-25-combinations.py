"""LeetCode #77 — Combinations (Medium)

Return every way to choose k numbers from 1..n.

Idea (backtracking, choose in increasing order with pruning):
    Build each combination in increasing order, so every set is produced only
    once. After picking a number, the next one starts just above it. Prune:
    if the numbers left are too few to fill the remaining slots, stop the
    loop early. With need slots left, the last useful start is n - need + 1.

Complexity:
    Time  O(C(n, k) * k) — every combination is built and copied once.
    Space O(k) — recursion depth and the current path, not counting output.
"""

from itertools import combinations


def combine(n: int, k: int) -> list[list[int]]:
    result = []

    def backtrack(start, path):
        need = k - len(path)
        if need == 0:
            result.append(path[:])
            return
        for x in range(start, n - need + 2):
            path.append(x)
            backtrack(x + 1, path)
            path.pop()

    backtrack(1, [])
    return result


if __name__ == "__main__":
    assert combine(4, 2) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert combine(1, 1) == [[1]]
    assert combine(3, 3) == [[1, 2, 3]]
    assert len(combine(5, 3)) == 10
    for n in range(1, 8):
        for k in range(1, n + 1):
            assert combine(n, k) == [list(c) for c in combinations(range(1, n + 1), k)]
    print("All tests passed.")
