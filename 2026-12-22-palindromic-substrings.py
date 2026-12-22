"""LeetCode #647 — Palindromic Substrings (Medium)

Return how many substrings of s are palindromes. Substrings at different
positions count separately, even if they have the same text.

Idea (count while expanding around the center):
    Each palindrome has exactly one center, a character or the gap between two.
    Expand from every center while both ends match. Each successful step is one
    more palindrome, so counting the steps counts every palindrome exactly once.

Complexity:
    Time  O(n^2) — 2n - 1 centers, each expanding up to n/2 steps.
    Space O(1) — two indices and a counter.
"""


def count_substrings(s: str) -> int:
    count = 0
    for center in range(2 * len(s) - 1):
        # Even centers sit on a character, odd ones between two characters.
        left = center // 2
        right = left + center % 2
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
    return count


if __name__ == "__main__":
    assert count_substrings("abc") == 3  # only the single letters
    assert count_substrings("aaa") == 6
    assert count_substrings("abba") == 6  # 4 letters, "bb" and "abba"
    assert count_substrings("a") == 1
    assert count_substrings("") == 0
    print("All tests passed.")
