"""LeetCode #7 — Reverse Integer (Medium)

Reverse the digits of a 32-bit signed integer. If the result does not fit in
32 bits, return 0.

Idea (reverse digits with a 32-bit check):
    Work on the absolute value and put the sign back at the end. Move digits
    from the end of x onto the result one at a time. Python integers never
    overflow, so the check is done on the final value against the 32-bit
    range; in a fixed-width language you would check before each multiply.

Complexity:
    Time  O(log |x|) — one step per digit.
    Space O(1).
"""

INT_MIN, INT_MAX = -(2**31), 2**31 - 1


def reverse(x: int) -> int:
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x:
        result = result * 10 + x % 10
        x //= 10
    result *= sign
    return result if INT_MIN <= result <= INT_MAX else 0


if __name__ == "__main__":
    assert reverse(123) == 321
    assert reverse(-123) == -321
    assert reverse(120) == 21  # the trailing zero disappears
    assert reverse(0) == 0
    assert reverse(1534236469) == 0  # 9646324351 does not fit
    assert reverse(-2147483412) == -2143847412  # fits, just barely
    for x in range(-3000, 3000):
        expected = int(str(abs(x))[::-1]) * (-1 if x < 0 else 1)
        assert reverse(x) == expected, x
    print("All tests passed.")
