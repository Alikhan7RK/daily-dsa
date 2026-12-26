"""LeetCode #12 — Integer to Roman (Medium)

Convert an integer from 1 to 3999 to a Roman numeral.

Idea (greedy over values including subtractive pairs):
    List the symbols from largest to smallest, including the six subtractive
    forms (CM = 900, CD = 400, XC = 90, XL = 40, IX = 9, IV = 4). Then
    repeatedly take the largest value that still fits and write its symbol.
    With the subtractive forms in the table, the greedy choice is always the
    correct Roman form.

Complexity:
    Time  O(1) — at most 15 symbols for numbers up to 3999.
    Space O(1).
"""

VALUES = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def int_to_roman(num: int) -> str:
    parts = []
    for value, symbol in VALUES:
        count, num = divmod(num, value)
        parts.append(symbol * count)
    return "".join(parts)


def roman_to_int(s):
    single = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for a, b in zip(s, s[1:] + " "):
        v = single[a]
        total += -v if b != " " and single[b] > v else v
    return total


if __name__ == "__main__":
    assert int_to_roman(3749) == "MMMDCCXLIX"
    assert int_to_roman(58) == "LVIII"
    assert int_to_roman(1994) == "MCMXCIV"
    assert int_to_roman(4) == "IV"
    assert int_to_roman(3999) == "MMMCMXCIX"
    for n in range(1, 4000):
        assert roman_to_int(int_to_roman(n)) == n, n
    print("All tests passed.")
