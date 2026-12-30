# Idea: negatives use 32-bit two's complement, so add 2^32 first. Then take the
# lowest 4 bits as one hex digit and shift right until nothing is left.
# Time: O(1) (at most 8 digits), Space: O(1)

DIGITS = "0123456789abcdef"


def to_hex(num: int) -> str:
    if num == 0:
        return "0"
    num &= 0xFFFFFFFF
    out = []
    while num:
        out.append(DIGITS[num & 15])
        num >>= 4
    return "".join(reversed(out))


if __name__ == "__main__":
    assert to_hex(26) == "1a"
    assert to_hex(-1) == "ffffffff"
    assert to_hex(0) == "0"
    assert to_hex(-2147483648) == "80000000"
    for n in range(-3000, 3000):
        assert to_hex(n) == format(n & 0xFFFFFFFF, "x"), n
    print("All tests passed.")
