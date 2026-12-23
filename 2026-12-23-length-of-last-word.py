"""LeetCode #58 — Length of Last Word (Easy)

Return the length of the last word in s, where words are separated by spaces
and s may have extra spaces anywhere.

Idea (scan from the end):
    Start at the last character and skip trailing spaces. Then count
    characters until the next space or the start of the string. Only the last
    word is ever read.

Complexity:
    Time  O(n) — in the worst case (one long word) every character is read.
    Space O(1).
"""


def length_of_last_word(s: str) -> int:
    i = len(s) - 1
    while i >= 0 and s[i] == " ":
        i -= 1
    length = 0
    while i >= 0 and s[i] != " ":
        length += 1
        i -= 1
    return length


if __name__ == "__main__":
    assert length_of_last_word("Hello World") == 5
    assert length_of_last_word("   fly me   to   the moon  ") == 4
    assert length_of_last_word("luffy is still joyboy") == 6
    assert length_of_last_word("a") == 1
    assert length_of_last_word("a   ") == 1  # trailing spaces
    assert length_of_last_word("word") == 4
    print("All tests passed.")
