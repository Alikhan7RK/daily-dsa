"""LeetCode #168 — Excel Sheet Column Title (Easy)

Turn a column number into its Excel title: 1 -> A, 26 -> Z, 27 -> AA.

Idea (base 26 without a zero digit):
    This is almost base 26, except the digits run 1..26 (A..Z) and there is no
    zero. Subtracting 1 before each step shifts the digits to 0..25, so the
    usual divmod works: the remainder picks the letter, the quotient is what
    is left to convert. Letters come out last-first, so reverse at the end.

Complexity:
    Time  O(log n) — one step per letter.
    Space O(log n) — for the result.
"""


def convert_to_title(column_number: int) -> str:
    letters = []
    n = column_number
    while n:
        n, r = divmod(n - 1, 26)
        letters.append(chr(ord("A") + r))
    return "".join(reversed(letters))


def title_to_number(title):
    n = 0
    for ch in title:
        n = n * 26 + ord(ch) - ord("A") + 1
    return n


if __name__ == "__main__":
    assert convert_to_title(1) == "A"
    assert convert_to_title(26) == "Z"  # no zero digit: not "A@"
    assert convert_to_title(27) == "AA"
    assert convert_to_title(28) == "AB"
    assert convert_to_title(701) == "ZY"
    assert convert_to_title(702) == "ZZ"
    assert convert_to_title(703) == "AAA"
    for n in range(1, 20000):
        assert title_to_number(convert_to_title(n)) == n, n
    print("All tests passed.")
