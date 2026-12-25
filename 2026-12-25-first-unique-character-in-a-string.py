"""LeetCode #387 — First Unique Character in a String (Easy)

Return the index of the first character that appears exactly once in s, or
-1 if there is none.

Idea (count, then scan):
    First count every character. Then scan s in order and return the first
    index whose character has a count of 1. Two passes, because a character
    can only be called unique after the whole string has been seen.

Complexity:
    Time  O(n) — two passes.
    Space O(1) — at most 26 lowercase letters in the count.
"""

from collections import Counter


def first_uniq_char(s: str) -> int:
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert first_uniq_char("leetcode") == 0
    assert first_uniq_char("loveleetcode") == 2
    assert first_uniq_char("aabb") == -1
    assert first_uniq_char("z") == 0
    assert first_uniq_char("aadadaad") == -1
    print("All tests passed.")
