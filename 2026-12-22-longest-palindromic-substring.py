"""LeetCode #5 — Longest Palindromic Substring (Medium)

Return the longest contiguous part of s that reads the same forwards and
backwards. If several share the maximum length, any of them is accepted.

Idea (expand around the center):
    Every palindrome is symmetric around its center, which is either one
    character (odd length) or the gap between two (even length). Start from
    each of the 2n - 1 centers and move both ends outwards while the characters
    match. Remember the longest stretch found.

Complexity:
    Time  O(n^2) — 2n - 1 centers, each expanding up to n/2 steps.
    Space O(1) — only indices are stored, apart from the returned slice.
"""


def longest_palindrome(s: str) -> str:
    start, length = 0, 0
    for center in range(len(s)):
        for left, right in ((center, center), (center, center + 1)):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # The loop overshoots by one on each side.
            if right - left - 1 > length:
                start, length = left + 1, right - left - 1
    return s[start:start + length]


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"  # even length
    assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"
    assert longest_palindrome("aaaa") == "aaaa"
    assert longest_palindrome("a") == "a"
    print("All tests passed.")
