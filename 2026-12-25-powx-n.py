"""LeetCode #50 — Pow(x, n) (Medium)

Compute x raised to the integer power n (n may be negative) without using
the built-in power operator.

Idea (fast exponentiation):
    Multiplying x n times is too slow for n near 2^31. Instead look at the
    bits of n: x^13 = x^8 * x^4 * x^1 because 13 = 1101 in binary. Square x
    at every step (x, x^2, x^4, x^8, ...) and multiply it into the result
    whenever the current bit of n is 1. A negative n means 1 / x^|n|.

Complexity:
    Time  O(log |n|) — one step per bit of n.
    Space O(1).
"""

import math


def my_pow(x: float, n: int) -> float:
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result


if __name__ == "__main__":
    assert math.isclose(my_pow(2.0, 10), 1024.0)
    assert math.isclose(my_pow(2.1, 3), 9.261)
    assert math.isclose(my_pow(2.0, -2), 0.25)
    assert my_pow(5.0, 0) == 1.0
    assert my_pow(1.0, 2**31 - 1) == 1.0  # huge n stays fast
    assert math.isclose(my_pow(-2.0, 3), -8.0)  # odd power keeps the sign
    for base in (0.5, 1.5, -3.0):
        for n in range(-10, 11):
            assert math.isclose(my_pow(base, n), base**n), (base, n)
    print("All tests passed.")
