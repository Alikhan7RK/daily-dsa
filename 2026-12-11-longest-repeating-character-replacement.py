"""LeetCode #424 — Longest Repeating Character Replacement (Medium)

You may change at most k characters of s (uppercase letters). Return the
length of the longest substring that can be made of one repeated letter.

Idea (sliding window):
    A window can be made uniform if (window size - count of its most common
    letter) <= k, since those are the letters to replace. Expand the window to
    the right; when it needs more than k replacements, slide the left edge
    forward one step. The window never shrinks, so its final size is the
    best length seen.

Complexity:
    Time  O(n) — each character enters and leaves the window once.
    Space O(1) — counts for at most 26 letters.
"""


def character_replacement(s: str, k: int) -> int:
    counts = {}
    left = top = 0
    for right, ch in enumerate(s):
        counts[ch] = counts.get(ch, 0) + 1
        top = max(top, counts[ch])
        if (right - left + 1) - top > k:
            counts[s[left]] -= 1
            left += 1
    return len(s) - left


if __name__ == "__main__":
    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4
    assert character_replacement("", 3) == 0
    assert character_replacement("A", 0) == 1
    assert character_replacement("ABCDE", 0) == 1
    print("All tests passed.")
