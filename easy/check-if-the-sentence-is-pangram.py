# Idea: a pangram uses all 26 letters, so the set of its characters must have
# 26 members (the input is lowercase letters only).
# Time: O(n), Space: O(1)


def check_if_pangram(sentence: str) -> bool:
    return len(set(sentence)) == 26


if __name__ == "__main__":
    assert check_if_pangram("thequickbrownfoxjumpsoverthelazydog") is True
    assert check_if_pangram("leetcode") is False
    assert check_if_pangram("abcdefghijklmnopqrstuvwxy") is False  # no z
    assert check_if_pangram("zyxwvutsrqponmlkjihgfedcba" * 2) is True
    print("All tests passed.")
