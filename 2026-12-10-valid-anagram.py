"""LeetCode #242 — Valid Anagram (Easy)

Return True if t is an anagram of s: the same letters with the same counts,
in any order.

Idea (character counts):
    Count each character in s, then subtract the counts for t. If every count
    ends at zero, both strings use exactly the same letters. A length check
    first rules out the easy mismatches.

Complexity:
    Time  O(n) — one pass over each string.
    Space O(k) — k distinct characters (26 for lowercase English).
"""


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram")
    assert not is_anagram("rat", "car")
    assert is_anagram("", "")
    assert not is_anagram("a", "ab")
    assert not is_anagram("aacc", "ccac")
    print("All tests passed.")
