# Idea: s is a repeated block exactly when s appears inside (s + s) with the
# first and last characters removed, i.e. at a shift other than 0 or len(s).
# Time: O(n) on average with Python's search, Space: O(n)


def repeated_substring_pattern(s: str) -> bool:
    return s in (s + s)[1:-1]


def brute_force(s):
    n = len(s)
    return any(n % k == 0 and s[:k] * (n // k) == s for k in range(1, n // 2 + 1))


if __name__ == "__main__":
    from itertools import product

    assert repeated_substring_pattern("abab") is True
    assert repeated_substring_pattern("aba") is False
    assert repeated_substring_pattern("abcabcabcabc") is True
    assert repeated_substring_pattern("a") is False  # one copy is not a repeat
    for n in range(1, 11):
        for chars in product("ab", repeat=n):
            s = "".join(chars)
            assert repeated_substring_pattern(s) == brute_force(s), s
    print("All tests passed.")
