"""LeetCode #72 — Edit Distance (Medium)

Return the fewest insertions, deletions and replacements of single
characters needed to turn word1 into word2.

Idea (DP on prefixes):
    Let d[i][j] be the answer for the first i characters of word1 and the
    first j of word2. If the last characters are equal, nothing needs to
    change: d[i][j] = d[i - 1][j - 1]. Otherwise do one operation, the
    cheapest of: replace (d[i - 1][j - 1]), delete from word1 (d[i - 1][j]),
    or insert into word1 (d[i][j - 1]). Turning a prefix into an empty string
    costs its length. Only the previous row is needed, so one row is kept.

Complexity:
    Time  O(m * n) — one cell per pair of prefixes.
    Space O(n) — one row of the table.
"""


def min_distance(word1: str, word2: str) -> int:
    prev = list(range(len(word2) + 1))
    for i in range(1, len(word1) + 1):
        cur = [i] + [0] * len(word2)
        for j in range(1, len(word2) + 1):
            if word1[i - 1] == word2[j - 1]:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


if __name__ == "__main__":
    assert min_distance("horse", "ros") == 3
    assert min_distance("intention", "execution") == 5
    assert min_distance("", "abc") == 3  # insert everything
    assert min_distance("abc", "") == 3  # delete everything
    assert min_distance("abc", "abc") == 0
    assert min_distance("a", "b") == 1
    print("All tests passed.")
