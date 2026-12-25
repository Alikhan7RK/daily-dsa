"""LeetCode #383 — Ransom Note (Easy)

Return True if ransom_note can be built from the letters of magazine, using
each magazine letter at most once.

Idea (count letters):
    Count the letters in both strings. The note can be built exactly when, for
    every letter, the magazine has at least as many copies as the note needs.

Complexity:
    Time  O(m + n) — counting both strings.
    Space O(1) — at most 26 lowercase letters in each count.
"""

from collections import Counter


def can_construct(ransom_note: str, magazine: str) -> bool:
    have = Counter(magazine)
    return all(have[ch] >= count for ch, count in Counter(ransom_note).items())


if __name__ == "__main__":
    assert can_construct("a", "b") is False
    assert can_construct("aa", "ab") is False  # not enough copies of a
    assert can_construct("aa", "aab") is True
    assert can_construct("", "xyz") is True
    assert can_construct("abc", "cba") is True  # order does not matter
    print("All tests passed.")
