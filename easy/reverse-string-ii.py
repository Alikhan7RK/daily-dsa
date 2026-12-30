# Idea: walk the string in steps of 2k and reverse the first k characters of
# each block; slicing handles a short last block automatically.
# Time: O(n), Space: O(n)


def reverse_str(s: str, k: int) -> str:
    chars = list(s)
    for start in range(0, len(chars), 2 * k):
        chars[start:start + k] = reversed(chars[start:start + k])
    return "".join(chars)


if __name__ == "__main__":
    assert reverse_str("abcdefg", 2) == "bacdfeg"
    assert reverse_str("abcd", 2) == "bacd"
    assert reverse_str("abc", 5) == "cba"  # fewer than k left: reverse all
    assert reverse_str("abcdef", 1) == "abcdef"
    print("All tests passed.")
