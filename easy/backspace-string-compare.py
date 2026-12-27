# Idea: read both strings from the end, where each '#' skips one earlier
# character, and compare the characters that survive one by one.
# Time: O(n + m), Space: O(1)


def backspace_compare(s: str, t: str) -> bool:
    def previous_kept(text: str, i: int) -> int:
        """Index of the nearest surviving character at or before i, or -1."""
        skip = 0
        while i >= 0:
            if text[i] == "#":
                skip += 1
            elif skip > 0:
                skip -= 1
            else:
                return i
            i -= 1
        return -1

    i, j = len(s) - 1, len(t) - 1
    while True:
        i, j = previous_kept(s, i), previous_kept(t, j)
        if i < 0 or j < 0:
            return i < 0 and j < 0  # equal only if both ran out together
        if s[i] != t[j]:
            return False
        i -= 1
        j -= 1


if __name__ == "__main__":
    assert backspace_compare("ab#c", "ad#c")
    assert backspace_compare("ab##", "c#d#")  # both become empty
    assert not backspace_compare("a#c", "b")
    assert backspace_compare("a##c", "#a#c")  # backspace on empty text
    assert not backspace_compare("ab", "b")
    print("All tests passed.")
