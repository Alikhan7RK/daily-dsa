"""LeetCode #1143 — Longest Common Subsequence (Medium)

Return the length of the longest sequence of characters that appears, in
order but not necessarily together, in both strings.

Idea (DP on prefixes):
    Let L[i][j] be the answer for the first i characters of text1 and the
    first j of text2. If the last characters match, they extend the best
    answer without them: L[i][j] = L[i - 1][j - 1] + 1. If not, at least one
    of them is unused: L[i][j] = max(L[i - 1][j], L[i][j - 1]). Each row only
    needs the previous row, so one row is kept.

Complexity:
    Time  O(m * n) — one cell per pair of prefixes.
    Space O(n) — one row of the table.
"""

import random
from itertools import combinations


def longest_common_subsequence(text1: str, text2: str) -> int:
    prev = [0] * (len(text2) + 1)
    for i in range(1, len(text1) + 1):
        cur = [0] * (len(text2) + 1)
        for j in range(1, len(text2) + 1):
            if text1[i - 1] == text2[j - 1]:
                cur[j] = prev[j - 1] + 1
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


def brute_force(a, b):
    subsequences = {"".join(c) for r in range(len(a) + 1) for c in combinations(a, r)}
    best = 0
    for sub in subsequences:
        it = iter(b)
        if all(ch in it for ch in sub):  # is sub a subsequence of b?
            best = max(best, len(sub))
    return best


if __name__ == "__main__":
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0
    assert longest_common_subsequence("", "a") == 0
    assert longest_common_subsequence("bl", "yby") == 1
    rng = random.Random(1143)
    for _ in range(200):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        assert longest_common_subsequence(a, b) == brute_force(a, b), (a, b)
    print("All tests passed.")
