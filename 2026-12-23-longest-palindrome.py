"""LeetCode #409 — Longest Palindrome (Easy)

Return the length of the longest palindrome that can be built from the
letters of s (case-sensitive, each letter used at most as often as it
appears).

Idea (count letter pairs):
    A palindrome is built from pairs placed symmetrically, plus at most one
    single letter in the middle. So use count // 2 pairs of every letter. If
    any letter is left over (the pairs did not use the whole string), one of
    them can go in the middle for one extra character.

Complexity:
    Time  O(n) — one pass to count the letters.
    Space O(1) — at most 52 distinct letters.
"""

from collections import Counter


def longest_palindrome(s: str) -> int:
    length = sum(count // 2 * 2 for count in Counter(s).values())
    return length + 1 if length < len(s) else length


if __name__ == "__main__":
    assert longest_palindrome("abccccdd") == 7  # e.g. "dccaccd"
    assert longest_palindrome("a") == 1
    assert longest_palindrome("bb") == 2
    assert longest_palindrome("ccc") == 3
    assert longest_palindrome("Aa") == 1  # case-sensitive
    assert longest_palindrome("aabbcc") == 6  # no letter left for the middle
    print("All tests passed.")
