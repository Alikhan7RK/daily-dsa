"""LeetCode #9 — Palindrome Number (Easy)

Return True if the integer x reads the same forwards and backwards, without
converting it to a string.

Idea (reverse half of the digits):
    Negative numbers are never palindromes (the minus sign has no partner), and
    neither is a number ending in 0 unless it is 0 itself. Otherwise move
    digits from the end of x onto a reversed number until the reversed half is
    at least as long as what is left. For an even digit count the two halves
    must be equal; for an odd count, drop the middle digit (rev // 10) first.

Complexity:
    Time  O(log x) — half of the digits are processed.
    Space O(1).
"""


def is_palindrome(x: int) -> bool:
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    rev = 0
    while x > rev:
        rev = rev * 10 + x % 10
        x //= 10
    return x == rev or x == rev // 10


if __name__ == "__main__":
    assert is_palindrome(121) is True
    assert is_palindrome(-121) is False  # reads 121- backwards
    assert is_palindrome(10) is False
    assert is_palindrome(0) is True
    assert is_palindrome(1221) is True  # even number of digits
    assert is_palindrome(12321) is True  # odd number of digits
    for x in range(-50, 20000):
        assert is_palindrome(x) == (str(x) == str(x)[::-1]), x
    print("All tests passed.")
