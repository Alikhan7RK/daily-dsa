"""LeetCode #190 — Reverse Bits (Easy)

Reverse the bits of a 32-bit unsigned integer.

Idea (shift bits out and in):
    Repeat 32 times: take the lowest bit of n (n & 1), shift the result left
    and put that bit in, then shift n right. The bit read first ends up
    highest, so after 32 rounds the order is fully reversed. Leading zeros of
    n become trailing zeros of the result, which is why it must be exactly 32
    rounds.

Complexity:
    Time  O(1) — always 32 steps.
    Space O(1).
"""


def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


if __name__ == "__main__":
    assert reverse_bits(43261596) == 964176192
    assert reverse_bits(4294967293) == 3221225471
    assert reverse_bits(0) == 0
    assert reverse_bits(1) == 2**31  # lowest bit becomes the highest
    for x in list(range(2000)) + [2**32 - 1, 2**31, 123456789]:
        assert reverse_bits(x) == int(f"{x:032b}"[::-1], 2), x
    print("All tests passed.")
