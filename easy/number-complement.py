# Idea: flip only the bits up to the highest set bit: XOR num with a mask of
# that many ones, which is 2^(bit length) - 1.
# Time: O(1), Space: O(1)


def find_complement(num: int) -> int:
    mask = (1 << num.bit_length()) - 1
    return num ^ mask


if __name__ == "__main__":
    assert find_complement(5) == 2  # 101 -> 010
    assert find_complement(1) == 0
    assert find_complement(7) == 0
    assert find_complement(8) == 7  # 1000 -> 0111
    for n in range(1, 5000):
        flipped = "".join("1" if b == "0" else "0" for b in bin(n)[2:])
        assert find_complement(n) == int(flipped, 2), n
    print("All tests passed.")
