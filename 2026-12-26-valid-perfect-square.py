"""LeetCode #367 — Valid Perfect Square (Easy)

Return True if num is a perfect square, without a square-root function.

Idea (binary search on the root):
    Squares grow with their root, so binary search for an integer r with
    r * r == num. If mid * mid is too small, the root is larger than mid; if
    it is too big, the root is smaller. If the range empties, no integer root
    exists.

Complexity:
    Time  O(log num).
    Space O(1).
"""

import math


def is_perfect_square(num: int) -> bool:
    lo, hi = 1, num
    while lo <= hi:
        mid = (lo + hi) // 2
        square = mid * mid
        if square == num:
            return True
        if square < num:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


if __name__ == "__main__":
    assert is_perfect_square(16) is True
    assert is_perfect_square(14) is False
    assert is_perfect_square(1) is True
    assert is_perfect_square(2147395600) is True  # 46340^2
    assert is_perfect_square(2147483647) is False
    for n in range(1, 20000):
        assert is_perfect_square(n) == (math.isqrt(n) ** 2 == n), n
    print("All tests passed.")
