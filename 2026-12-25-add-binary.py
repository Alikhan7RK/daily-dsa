"""LeetCode #67 — Add Binary (Easy)

Given two binary strings, return their sum as a binary string.

Idea (add from the right with a carry):
    Add the numbers like on paper: start at the last digit of each string,
    add the two digits and the carry, write total % 2 and carry total // 2.
    Keep going while either string has digits left or a carry remains. The
    digits come out last-first, so reverse them at the end.

Complexity:
    Time  O(max(m, n)) — one step per digit of the longer string.
    Space O(max(m, n)) — for the result.
"""

import random


def add_binary(a: str, b: str) -> str:
    i, j = len(a) - 1, len(b) - 1
    carry = 0
    digits = []
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += int(a[i])
            i -= 1
        if j >= 0:
            total += int(b[j])
            j -= 1
        digits.append(str(total % 2))
        carry = total // 2
    return "".join(reversed(digits))


if __name__ == "__main__":
    assert add_binary("11", "1") == "100"
    assert add_binary("1010", "1011") == "10101"
    assert add_binary("0", "0") == "0"
    assert add_binary("1", "111") == "1000"  # carry creates a new digit
    rng = random.Random(67)
    for _ in range(300):
        x, y = rng.randint(0, 5000), rng.randint(0, 5000)
        assert add_binary(bin(x)[2:], bin(y)[2:]) == bin(x + y)[2:], (x, y)
    print("All tests passed.")
