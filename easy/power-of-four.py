# Idea: a power of four is a power of two (one bit set) whose bit sits at an
# even position; the mask 0x55555555 has exactly those positions set.
# Time: O(1), Space: O(1)


def is_power_of_four(n: int) -> bool:
    return n > 0 and n & (n - 1) == 0 and n & 0x55555555 != 0


if __name__ == "__main__":
    assert is_power_of_four(16) is True
    assert is_power_of_four(5) is False
    assert is_power_of_four(1) is True  # 4^0
    assert is_power_of_four(8) is False  # power of two, not of four
    assert is_power_of_four(0) is False
    assert is_power_of_four(-4) is False
    powers = {4**k for k in range(16)}
    for n in range(-10, 70000):
        assert is_power_of_four(n) == (n in powers), n
    assert is_power_of_four(4**15) is True
    print("All tests passed.")
