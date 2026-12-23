"""LeetCode #69 — Sqrt(x) (Easy)

Return the square root of a non-negative integer x, rounded down, without
using a built-in power or square-root function.

Idea (binary search on the answer):
    The answer is the largest r with r * r <= x, and it lies in [0, x]. If
    mid * mid <= x, mid could be the answer, so keep it as the new low end;
    otherwise the answer is below mid. Using mid = (lo + hi + 1) // 2 rounds
    up, so the range always shrinks and the loop cannot get stuck.

Complexity:
    Time  O(log x) — the range halves each step.
    Space O(1).
"""

import math


def my_sqrt(x: int) -> int:
    lo, hi = 0, x
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


if __name__ == "__main__":
    assert my_sqrt(4) == 2
    assert my_sqrt(8) == 2  # 2.828... rounds down
    assert my_sqrt(0) == 0
    assert my_sqrt(1) == 1
    assert my_sqrt(2147395599) == 46339
    assert my_sqrt(2**31 - 1) == 46340  # largest 32-bit input
    for x in range(2000):
        assert my_sqrt(x) == math.isqrt(x), x  # math.isqrt only checks the result
    print("All tests passed.")
