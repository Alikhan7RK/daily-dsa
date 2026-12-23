"""LeetCode #13 — Roman to Integer (Easy)

Convert a Roman numeral (I, V, X, L, C, D, M) to an integer.

Idea (subtract when a smaller value comes first):
    Normally the symbol values just add up. The only exception is the six
    subtractive pairs (IV, IX, XL, XC, CD, CM), where a smaller symbol sits
    right before a larger one. So walk left to right: if the current value is
    smaller than the next one, subtract it; otherwise add it.

Complexity:
    Time  O(n) — one pass over the string.
    Space O(1) — the value table has seven entries.
"""

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s: str) -> int:
    total = 0
    for i, ch in enumerate(s):
        value = VALUES[ch]
        if i + 1 < len(s) and value < VALUES[s[i + 1]]:
            total -= value
        else:
            total += value
    return total


if __name__ == "__main__":
    assert roman_to_int("III") == 3
    assert roman_to_int("LVIII") == 58
    assert roman_to_int("MCMXCIV") == 1994
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("MMMCMXCIX") == 3999  # largest valid numeral
    print("All tests passed.")
