# Idea: only three forms are allowed: all capitals, all lowercase, or only the
# first letter capital. Check the word against each one.
# Time: O(n), Space: O(1)


def detect_capital_use(word: str) -> bool:
    return word.isupper() or word.islower() or (word[0].isupper() and word[1:].islower())


if __name__ == "__main__":
    assert detect_capital_use("USA") is True
    assert detect_capital_use("leetcode") is True
    assert detect_capital_use("Google") is True
    assert detect_capital_use("FlaG") is False
    assert detect_capital_use("g") is True
    assert detect_capital_use("G") is True
    assert detect_capital_use("gOOGLE") is False
    print("All tests passed.")
