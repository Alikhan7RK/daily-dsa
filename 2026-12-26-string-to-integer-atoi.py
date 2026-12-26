"""LeetCode #8 — String to Integer (atoi) (Medium)

Convert a string to a 32-bit signed integer like C's atoi: skip leading
spaces, read an optional sign, read digits until a non-digit, and clamp the
result to the 32-bit range. No digits means 0.

Idea (parse step by step and clamp):
    Follow the rules in order with an index: skip spaces, take one "+" or "-",
    then build the number from consecutive digits. Anything after the digits
    is ignored. Clamp to [-2^31, 2^31 - 1] at the end (Python integers do not
    overflow while building).

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""

INT_MIN, INT_MAX = -(2**31), 2**31 - 1


def my_atoi(s: str) -> int:
    i, n = 0, len(s)
    while i < n and s[i] == " ":
        i += 1
    sign = 1
    if i < n and s[i] in "+-":
        sign = -1 if s[i] == "-" else 1
        i += 1
    value = 0
    while i < n and s[i].isdigit():
        value = value * 10 + int(s[i])
        i += 1
    return max(INT_MIN, min(INT_MAX, sign * value))


if __name__ == "__main__":
    assert my_atoi("42") == 42
    assert my_atoi("   -042") == -42
    assert my_atoi("1337c0d3") == 1337  # stops at the first non-digit
    assert my_atoi("0-1") == 0
    assert my_atoi("words and 987") == 0  # no leading digits
    assert my_atoi("-91283472332") == INT_MIN  # clamped
    assert my_atoi("91283472332") == INT_MAX
    assert my_atoi("+-12") == 0  # only one sign allowed
    assert my_atoi("") == 0
    print("All tests passed.")
