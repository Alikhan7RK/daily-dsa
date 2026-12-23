"""LeetCode #567 — Permutation in String (Medium)

Return True if s2 contains a permutation of s1 as a contiguous substring.
Both strings contain only lowercase letters.

Idea (fixed-size window with count arrays):
    A permutation of s1 is any substring of the same length with the same
    letter counts. Keep 26-slot count arrays for s1 and for the current window
    of s2. Each step adds the new letter on the right and, once the window is
    full, removes the letter that falls out on the left. Return True as soon
    as the two arrays are equal.

Complexity:
    Time  O(n) — n = len(s2); each step changes two slots and compares 26.
    Space O(1) — two arrays of 26 counts.
"""


def check_inclusion(s1: str, s2: str) -> bool:
    m = len(s1)
    if m > len(s2):
        return False
    need = [0] * 26
    window = [0] * 26
    for ch in s1:
        need[ord(ch) - ord("a")] += 1
    for i, ch in enumerate(s2):
        window[ord(ch) - ord("a")] += 1
        if i >= m:
            window[ord(s2[i - m]) - ord("a")] -= 1
        if window == need:
            return True
    return False


if __name__ == "__main__":
    assert check_inclusion("ab", "eidbaooo") is True  # "ba"
    assert check_inclusion("ab", "eidboaoo") is False
    assert check_inclusion("adc", "dcda") is True  # "cda"
    assert check_inclusion("a", "a") is True
    assert check_inclusion("abc", "ab") is False  # s1 longer than s2
    assert check_inclusion("hello", "ooolleoooleh") is False
    print("All tests passed.")
