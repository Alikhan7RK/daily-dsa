# Idea: every rotation of s is a substring of s + s, so goal is a rotation
# exactly when the lengths match and goal appears in s + s.
# Time: O(n) on average with Python's search, Space: O(n)


def rotate_string(s: str, goal: str) -> bool:
    return len(s) == len(goal) and goal in s + s


if __name__ == "__main__":
    assert rotate_string("abcde", "cdeab") is True
    assert rotate_string("abcde", "abced") is False
    assert rotate_string("aa", "a") is False  # lengths differ
    assert rotate_string("", "") is True
    s = "abcab"
    for goal in ("abcab", "bcaba", "cabab", "ababc", "babca", "aabbc"):
        assert rotate_string(s, goal) == any(s[i:] + s[:i] == goal for i in range(len(s)))
    print("All tests passed.")
