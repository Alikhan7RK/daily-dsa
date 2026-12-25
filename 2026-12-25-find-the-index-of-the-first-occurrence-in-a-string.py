"""LeetCode #28 — Find the Index of the First Occurrence in a String (Easy)

Return the index of the first occurrence of needle in haystack, or -1 if it
does not occur.

Idea (KMP prefix table):
    A plain scan restarts from scratch after every mismatch. KMP avoids that.
    First build lps[i]: the length of the longest proper prefix of
    needle[:i + 1] that is also a suffix of it. While scanning haystack, keep
    k = how many characters of needle currently match. On a mismatch, fall
    back to k = lps[k - 1] instead of starting over, because those characters
    are already known to match. When k reaches len(needle), a match ends here.

Complexity:
    Time  O(n + m) — n = len(haystack), m = len(needle); k only moves forward
          once per character, so the fall-backs add up to at most that much.
    Space O(m) — the prefix table.
"""

import random


def str_str(haystack: str, needle: str) -> int:
    if not needle:
        return 0
    lps = [0] * len(needle)
    k = 0
    for i in range(1, len(needle)):
        while k and needle[i] != needle[k]:
            k = lps[k - 1]
        if needle[i] == needle[k]:
            k += 1
        lps[i] = k
    k = 0
    for i, ch in enumerate(haystack):
        while k and ch != needle[k]:
            k = lps[k - 1]
        if ch == needle[k]:
            k += 1
        if k == len(needle):
            return i - k + 1
    return -1


if __name__ == "__main__":
    assert str_str("sadbutsad", "sad") == 0
    assert str_str("leetcode", "leeto") == -1
    assert str_str("aaaaab", "aab") == 3  # needs a fall-back, not a restart
    assert str_str("mississippi", "issip") == 4
    assert str_str("a", "a") == 0
    assert str_str("abc", "") == 0
    rng = random.Random(28)
    for _ in range(500):
        hay = "".join(rng.choice("ab") for _ in range(rng.randint(0, 12)))
        needle = "".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
        assert str_str(hay, needle) == hay.find(needle), (hay, needle)
    print("All tests passed.")
