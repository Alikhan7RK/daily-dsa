"""LeetCode #392 — Is Subsequence (Easy)

Return True if s can be obtained from t by deleting some characters of t
without changing the order of the rest.

Idea (two pointers):
    Walk through t once and keep a pointer i into s. Whenever the current
    character of t equals s[i], that character is matched and i moves on.
    Matching as early as possible never hurts, so s is a subsequence exactly
    when every character of s gets matched.

Complexity:
    Time  O(len(t)) — one pass over t.
    Space O(1).
"""


def is_subsequence(s: str, t: str) -> bool:
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)


if __name__ == "__main__":
    assert is_subsequence("abc", "ahbgdc") is True
    assert is_subsequence("axc", "ahbgdc") is False
    assert is_subsequence("", "abc") is True  # empty string fits anywhere
    assert is_subsequence("a", "") is False
    assert is_subsequence("aaa", "aa") is False  # not enough copies
    assert is_subsequence("ace", "abcde") is True
    print("All tests passed.")
