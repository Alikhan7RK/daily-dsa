"""LeetCode #3 — Longest Substring Without Repeating Characters (Medium)

Return the length of the longest substring of s with no repeated character.

Idea (sliding window + last-seen index):
    Grow a window to the right one character at a time. Remember the last
    index of each character; if the new character already appears inside the
    window, jump the window's left edge just past that earlier occurrence.
    The window is always repeat-free, so its largest size is the answer.

Complexity:
    Time  O(n) — each character is processed once.
    Space O(k) — k distinct characters in the map.
"""


def length_of_longest_substring(s: str) -> int:
    last = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("abba") == 2
    print("All tests passed.")
