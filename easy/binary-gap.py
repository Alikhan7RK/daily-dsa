# Idea: scan the bits from low to high, remembering where the last 1 was; the
# answer is the largest distance between two consecutive 1s.
# Time: O(log n), Space: O(1)


def binary_gap(n: int) -> int:
    best, last, pos = 0, None, 0
    while n:
        if n & 1:
            if last is not None:
                best = max(best, pos - last)
            last = pos
        n >>= 1
        pos += 1
    return best


if __name__ == "__main__":
    assert binary_gap(22) == 2  # 10110
    assert binary_gap(8) == 0  # only one 1
    assert binary_gap(5) == 2  # 101
    for n in range(1, 5000):
        ones = [i for i, b in enumerate(bin(n)[:1:-1]) if b == "1"]
        expected = max((b - a for a, b in zip(ones, ones[1:])), default=0)
        assert binary_gap(n) == expected, n
    print("All tests passed.")
