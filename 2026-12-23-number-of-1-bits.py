"""LeetCode #191 — Number of 1 Bits (Easy)

Return how many bits are set to 1 in the binary form of a non-negative
integer n.

Idea (clear the lowest set bit):
    n & (n - 1) turns off the lowest 1 bit of n: subtracting 1 flips that bit
    and every 0 below it, so the AND keeps everything above it and clears the
    rest. Repeat until n is 0 and count the steps. This loops once per 1 bit,
    not once per bit.

Complexity:
    Time  O(k) — k is the number of 1 bits (at most 32 for LeetCode's inputs).
    Space O(1).
"""


def hamming_weight(n: int) -> int:
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


if __name__ == "__main__":
    assert hamming_weight(11) == 3  # 1011
    assert hamming_weight(128) == 1  # 10000000
    assert hamming_weight(2147483645) == 30
    assert hamming_weight(0) == 0
    for x in range(1024):
        assert hamming_weight(x) == bin(x).count("1"), x
    print("All tests passed.")
