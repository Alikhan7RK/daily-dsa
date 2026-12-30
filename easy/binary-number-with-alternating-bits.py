# Idea: if the bits alternate, n ^ (n >> 1) is all ones (like 0b111). A number
# x is all ones exactly when x & (x + 1) == 0.
# Time: O(1), Space: O(1)


def has_alternating_bits(n: int) -> bool:
    x = n ^ (n >> 1)
    return x & (x + 1) == 0


if __name__ == "__main__":
    assert has_alternating_bits(5) is True  # 101
    assert has_alternating_bits(7) is False  # 111
    assert has_alternating_bits(11) is False  # 1011
    assert has_alternating_bits(10) is True  # 1010
    for n in range(1, 20000):
        bits = bin(n)[2:]
        expected = all(a != b for a, b in zip(bits, bits[1:]))
        assert has_alternating_bits(n) == expected, n
    print("All tests passed.")
