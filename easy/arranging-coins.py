# Idea: k full rows need k(k + 1)/2 coins, which grows with k, so binary search
# for the largest k whose total is at most n.
# Time: O(log n), Space: O(1)


def arrange_coins(n: int) -> int:
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * (mid + 1) // 2 <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def slow(n):
    k = 0
    while (k + 1) * (k + 2) // 2 <= n:
        k += 1
    return k


if __name__ == "__main__":
    assert arrange_coins(5) == 2
    assert arrange_coins(8) == 3
    assert arrange_coins(1) == 1
    assert arrange_coins(0) == 0
    assert arrange_coins(2**31 - 1) == 65535
    for n in range(3000):
        assert arrange_coins(n) == slow(n), n
    print("All tests passed.")
