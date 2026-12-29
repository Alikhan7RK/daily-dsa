# Idea: bulls are positions with the same digit. Cows are digits the two share
# anywhere (the sum of the smaller counts per digit) minus the bulls.
# Time: O(n), Space: O(1) (10 digits)

from collections import Counter


def get_hint(secret: str, guess: str) -> str:
    bulls = sum(a == b for a, b in zip(secret, guess))
    shared = sum((Counter(secret) & Counter(guess)).values())
    return f"{bulls}A{shared - bulls}B"


if __name__ == "__main__":
    assert get_hint("1807", "7810") == "1A3B"
    assert get_hint("1123", "0111") == "1A1B"  # extra 1s do not count twice
    assert get_hint("1", "0") == "0A0B"
    assert get_hint("1234", "1234") == "4A0B"
    print("All tests passed.")
