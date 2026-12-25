"""LeetCode #205 — Isomorphic Strings (Easy)

Return True if the characters of s can be replaced to get t, where each
character always maps to the same character and no two characters map to the
same one (s and t have the same length).

Idea (two-way character mapping):
    Walk both strings together and record s -> t and t -> s mappings.
    setdefault stores a mapping the first time a character is seen and returns
    the stored one afterwards. If either stored partner disagrees with the
    current pair, the mapping is broken. Checking both directions catches
    "ab" -> "aa", where two letters would map to the same one.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — at most one entry per distinct character (a fixed alphabet).
"""


def is_isomorphic(s: str, t: str) -> bool:
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if s_to_t.setdefault(a, b) != b or t_to_s.setdefault(b, a) != a:
            return False
    return True


if __name__ == "__main__":
    assert is_isomorphic("egg", "add") is True
    assert is_isomorphic("foo", "bar") is False
    assert is_isomorphic("paper", "title") is True
    assert is_isomorphic("badc", "baba") is False  # b and d both map to b
    assert is_isomorphic("ab", "aa") is False  # needs the reverse check
    assert is_isomorphic("", "") is True
    print("All tests passed.")
