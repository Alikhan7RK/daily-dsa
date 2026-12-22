"""LeetCode #139 — Word Break (Medium)

Return True if s can be split into one or more words from word_dict. A word may
be used any number of times.

Idea (DP over prefixes):
    Let ok[i] mean that the first i characters can be split into words. The
    empty prefix can, so ok[0] is True. Prefix i works if some word ends exactly
    at i and the part before that word also works. The answer is ok[len(s)].

Complexity:
    Time  O(n * w * L) — n = len(s), w = number of words, L = longest word;
          each position compares every word once.
    Space O(n) — one flag per prefix.
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        # s.endswith(word, 0, i) checks whether word ends at position i.
        ok[i] = any(
            s.endswith(word, 0, i) and ok[i - len(word)] for word in word_dict
        )
    return ok[-1]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True  # word reused
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    # Taking "car" first is a dead end; the split is "ca" + "rs".
    assert word_break("cars", ["car", "ca", "rs"]) is True
    assert word_break("a", ["b"]) is False
    print("All tests passed.")
