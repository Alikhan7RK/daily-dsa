"""LeetCode #278 — First Bad Version (Easy)

Versions 1..n are good up to some version and bad from then on. Using as few
calls as possible to is_bad(version), find the first bad version.

Idea (binary search for the first bad one):
    The versions look like good, good, ..., bad, bad, so binary search fits.
    If mid is bad, the first bad version is mid or earlier: keep mid. If mid
    is good, it is after mid. Stop when the range has one version left.
    (On LeetCode is_bad is a global API; here it is passed in so the function
    can be tested.)

Complexity:
    Time  O(log n) — calls to is_bad.
    Space O(1).
"""


def first_bad_version(n: int, is_bad) -> int:
    lo, hi = 1, n
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


if __name__ == "__main__":
    assert first_bad_version(5, lambda v: v >= 4) == 4
    assert first_bad_version(1, lambda v: v >= 1) == 1
    assert first_bad_version(2**31 - 1, lambda v: v >= 2**31 - 1) == 2**31 - 1
    for n in range(1, 60):
        for bad in range(1, n + 1):
            calls = []

            def is_bad(v, bad=bad):
                calls.append(v)
                return v >= bad

            assert first_bad_version(n, is_bad) == bad, (n, bad)
            assert len(calls) <= n.bit_length(), (n, bad)  # logarithmic calls
    print("All tests passed.")
