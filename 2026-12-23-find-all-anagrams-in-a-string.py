"""LeetCode #438 — Find All Anagrams in a String (Medium)

Return every start index in s where a substring is an anagram of p.

Idea (fixed-size window with letter counts):
    An anagram of p has the same length and the same letter counts as p. Slide
    a window of len(p) over s, keeping its letter counts up to date: add the
    letter coming in on the right and remove the one leaving on the left.
    Wherever the window's counts equal p's counts, record the start index.

Complexity:
    Time  O(n) — each step updates two counts and compares at most 26 letters.
    Space O(1) — the count tables hold at most 26 lowercase letters.
"""

from collections import Counter


def find_anagrams(s: str, p: str) -> list[int]:
    m = len(p)
    if m > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:m])
    starts = [0] if window == need else []
    for i in range(m, len(s)):
        window[s[i]] += 1
        out = s[i - m]
        window[out] -= 1
        if window[out] == 0:
            del window[out]
        if window == need:
            starts.append(i - m + 1)
    return starts


if __name__ == "__main__":
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab") == [0, 1, 2]  # windows overlap
    assert find_anagrams("a", "ab") == []  # p longer than s
    assert find_anagrams("aaaa", "a") == [0, 1, 2, 3]
    assert find_anagrams("abc", "d") == []
    print("All tests passed.")
