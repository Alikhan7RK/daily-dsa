"""LeetCode #17 — Letter Combinations of a Phone Number (Medium)

Given a string of digits 2-9, return every letter string the digits could
spell on a phone keypad.

Idea (backtracking, one letter per digit):
    Build the strings one position at a time: for the digit at position i, try
    each of its letters, then fill the remaining positions the same way. When
    every digit has a letter, the string is complete. No digits means no
    combinations at all, not one empty combination.

Complexity:
    Time  O(4^n * n) — up to 4 letters per digit (7 and 9), each string built
          in O(n).
    Space O(n) — recursion depth and the current path, not counting output.
"""

KEYPAD = {
    "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
    "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
}


def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []
    result = []

    def backtrack(i, path):
        if i == len(digits):
            result.append("".join(path))
            return
        for letter in KEYPAD[digits[i]]:
            path.append(letter)
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result


if __name__ == "__main__":
    assert letter_combinations("23") == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    assert letter_combinations("") == []
    assert letter_combinations("2") == ["a", "b", "c"]
    assert len(letter_combinations("79")) == 16  # 4 * 4 letters
    assert len(set(letter_combinations("234"))) == 27  # no duplicates
    print("All tests passed.")
