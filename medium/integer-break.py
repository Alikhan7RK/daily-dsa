# Idea: 3s give the largest product (a 4 is as good as 2 + 2), so split off 3s;
# if a 1 would remain, use 2 + 2 instead of 3 + 1. n = 2 and 3 are special.
# Time: O(1) with pow (O(log n) multiplications), Space: O(1)


def integer_break(n: int) -> int:
    if n <= 3:
        return n - 1  # must split into at least two parts
    threes, rest = divmod(n, 3)
    if rest == 0:
        return 3**threes
    if rest == 1:
        return 3 ** (threes - 1) * 4
    return 3**threes * 2


def dp(n):
    best = [0, 1] + [0] * (n - 1)
    for i in range(2, n + 1):
        best[i] = max(max(j, best[j]) * (i - j) for j in range(1, i))
    return best[n]


if __name__ == "__main__":
    assert integer_break(2) == 1
    assert integer_break(10) == 36  # 3 + 3 + 4
    assert integer_break(3) == 2
    for n in range(2, 59):
        assert integer_break(n) == dp(n), n
    print("All tests passed.")
