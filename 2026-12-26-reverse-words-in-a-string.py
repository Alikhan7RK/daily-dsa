"""LeetCode #151 — Reverse Words in a String (Medium)

Reverse the order of the words in s. Words are separated by one or more
spaces; the result has single spaces and no leading or trailing ones.

Idea (collect words, then reverse their order):
    Scan s and cut out each word (a run of non-space characters), skipping
    any number of spaces. Then join the words in reverse order with single
    spaces. This is what " ".join(reversed(s.split())) does, written out.

Complexity:
    Time  O(n) — one scan, one join.
    Space O(n) — the list of words.
"""


def reverse_words(s: str) -> str:
    words = []
    i, n = 0, len(s)
    while i < n:
        while i < n and s[i] == " ":
            i += 1
        start = i
        while i < n and s[i] != " ":
            i += 1
        if start < i:
            words.append(s[start:i])
    return " ".join(reversed(words))


if __name__ == "__main__":
    assert reverse_words("the sky is blue") == "blue is sky the"
    assert reverse_words("  hello world  ") == "world hello"
    assert reverse_words("a good   example") == "example good a"
    assert reverse_words("single") == "single"
    assert reverse_words("   ") == ""
    for s in ("x  y z ", " ab   cd", "a"):
        assert reverse_words(s) == " ".join(reversed(s.split())), s
    print("All tests passed.")
