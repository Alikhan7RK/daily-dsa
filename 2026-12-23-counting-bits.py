"""LeetCode #338 — Counting Bits (Easy)

For every i from 0 to n, return how many 1 bits i has.

Idea (reuse the count of i >> 1):
    Shifting i right by one drops its last bit, so i has the same 1 bits as
    i >> 1 plus that last bit (i & 1). Since i >> 1 < i, its count is already
    known: bits[i] = bits[i >> 1] + (i & 1).

Complexity:
    Time  O(n) — constant work per number.
    Space O(1) — apart from the returned list.
"""


def count_bits(n: int) -> list[int]:
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


if __name__ == "__main__":
    assert count_bits(2) == [0, 1, 1]
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    assert count_bits(0) == [0]
    assert count_bits(500) == [bin(i).count("1") for i in range(501)]
    print("All tests passed.")
