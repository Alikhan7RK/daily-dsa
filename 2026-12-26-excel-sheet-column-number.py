"""LeetCode #171 — Excel Sheet Column Number (Easy)

Turn an Excel column title into its number: A -> 1, Z -> 26, AA -> 27.

Idea (read the title as base 26):
    Read the letters left to right like digits of a number: multiply what you
    have by 26 and add the value of the next letter (A = 1 ... Z = 26). It is
    the same loop as parsing a decimal string, just with base 26.

Complexity:
    Time  O(n) — one step per letter.
    Space O(1).
"""


def title_to_number(column_title: str) -> int:
    n = 0
    for ch in column_title:
        n = n * 26 + (ord(ch) - ord("A") + 1)
    return n


if __name__ == "__main__":
    assert title_to_number("A") == 1
    assert title_to_number("Z") == 26
    assert title_to_number("AB") == 28
    assert title_to_number("ZY") == 701
    assert title_to_number("FXSHRXW") == 2147483647
    print("All tests passed.")
