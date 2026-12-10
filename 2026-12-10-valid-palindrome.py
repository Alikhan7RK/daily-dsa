"""LeetCode #125 — Valid Palindrome (Easy)

After lowercasing and dropping every non-alphanumeric character, does the
string read the same forwards and backwards?

Idea (two pointers):
    Put one pointer at each end. Skip characters that aren't letters or digits,
    then compare the two characters case-insensitively; any mismatch means it
    isn't a palindrome. Move both pointers inward until they meet.

Complexity:
    Time  O(n) — each character is visited at most once.
    Space O(1) — no cleaned copy of the string is built.
"""


def is_palindrome(s: str) -> bool:
    i, j = 0, len(s) - 1
    while i < j:
        if not s[i].isalnum():
            i += 1
        elif not s[j].isalnum():
            j -= 1
        else:
            if s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1
    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    assert is_palindrome(" ")
    assert is_palindrome("")
    assert not is_palindrome("0P")
    print("All tests passed.")
