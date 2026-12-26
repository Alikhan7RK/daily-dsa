"""LeetCode #263 — Ugly Number (Easy)

An ugly number is a positive integer whose only prime factors are 2, 3 and
5. Return True if n is ugly (1 counts as ugly).

Idea (divide out 2, 3 and 5):
    Divide n by 2 as long as it divides evenly, then by 3, then by 5. If
    nothing but those factors was in n, what is left is 1. Zero and negative
    numbers are never ugly, and must be rejected first (0 would loop forever).

Complexity:
    Time  O(log n) — each division at least halves n.
    Space O(1).
"""


def is_ugly(n: int) -> bool:
    if n <= 0:
        return False
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1


def brute_force(n):
    if n <= 0:
        return False
    factors = set()
    d, m = 2, n
    while d * d <= m:
        while m % d == 0:
            factors.add(d)
            m //= d
        d += 1
    if m > 1:
        factors.add(m)
    return factors <= {2, 3, 5}


if __name__ == "__main__":
    assert is_ugly(6) is True
    assert is_ugly(1) is True
    assert is_ugly(14) is False  # 7 is a factor
    assert is_ugly(0) is False
    assert is_ugly(-30) is False
    for n in range(-10, 3000):
        assert is_ugly(n) == brute_force(n), n
    print("All tests passed.")
