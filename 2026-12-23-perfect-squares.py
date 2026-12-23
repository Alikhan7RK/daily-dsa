"""LeetCode #279 — Perfect Squares (Medium)

Return the least number of perfect squares (1, 4, 9, ...) that add up to n.

Idea (unbounded knapsack DP):
    Let best[i] be the answer for i. The last square used is some s <= i, and
    the rest must be the best way to make i - s, so
    best[i] = 1 + min(best[i - s]) over squares s <= i. Squares can be reused,
    so this is an unbounded knapsack. best[0] = 0.

Complexity:
    Time  O(n * sqrt(n)) — about sqrt(n) squares tried for each i.
    Space O(n) — the best table.
"""

from math import isqrt


def num_squares(n: int) -> int:
    squares = [k * k for k in range(1, isqrt(n) + 1)]
    best = [0] + [n] * n  # n ones is always possible, so n is an upper bound
    for i in range(1, n + 1):
        for s in squares:
            if s > i:
                break
            best[i] = min(best[i], best[i - s] + 1)
    return best[n]


if __name__ == "__main__":
    assert num_squares(12) == 3  # 4 + 4 + 4
    assert num_squares(13) == 2  # 4 + 9
    assert num_squares(1) == 1
    assert num_squares(16) == 1  # already a square
    assert num_squares(7) == 4  # 4 + 1 + 1 + 1, the worst case
    assert num_squares(43) == 3  # 25 + 9 + 9
    print("All tests passed.")
