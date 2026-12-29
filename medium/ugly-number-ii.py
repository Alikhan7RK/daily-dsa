# Idea: each ugly number is a smaller one times 2, 3 or 5; keep a pointer per
# factor, append the smallest candidate, and advance every pointer that made it.
# Time: O(n), Space: O(n)


def nth_ugly_number(n: int) -> int:
    ugly = [1]
    i2 = i3 = i5 = 0
    while len(ugly) < n:
        a, b, c = ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5
        nxt = min(a, b, c)
        ugly.append(nxt)
        i2 += nxt == a
        i3 += nxt == b
        i5 += nxt == c
    return ugly[n - 1]


def is_ugly(x):
    for p in (2, 3, 5):
        while x % p == 0:
            x //= p
    return x == 1


if __name__ == "__main__":
    assert nth_ugly_number(1) == 1
    assert nth_ugly_number(10) == 12
    assert nth_ugly_number(1690) == 2123366400
    slow = [x for x in range(1, 3000) if is_ugly(x)]
    for k, value in enumerate(slow, 1):
        assert nth_ugly_number(k) == value, k
    print("All tests passed.")
