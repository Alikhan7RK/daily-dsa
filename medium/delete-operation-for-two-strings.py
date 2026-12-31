# Idea: the letters we keep must be a common subsequence, so keep the longest
# one (LCS) and delete everything else: m + n - 2 * LCS deletions.
# Time: O(m * n), Space: O(n) for one DP row


def min_distance(word1: str, word2: str) -> int:
    prev = [0] * (len(word2) + 1)
    for a in word1:
        cur = [0] * (len(word2) + 1)
        for j, b in enumerate(word2, 1):
            cur[j] = prev[j - 1] + 1 if a == b else max(prev[j], cur[j - 1])
        prev = cur
    return len(word1) + len(word2) - 2 * prev[-1]


if __name__ == "__main__":
    assert min_distance("sea", "eat") == 2
    assert min_distance("leetcode", "etco") == 4
    assert min_distance("abc", "abc") == 0
    assert min_distance("", "ab") == 2
    assert min_distance("a", "b") == 2
    print("All tests passed.")
