# Idea: a power of two has exactly one bit set, and n & (n - 1) clears the
# lowest set bit, so the result is 0 only for powers of two (when n > 0).
# Time: O(1), Space: O(1)


def is_power_of_two(n: int) -> bool:
    return n > 0 and n & (n - 1) == 0


if __name__ == "__main__":
    assert is_power_of_two(1)  # 2^0
    assert is_power_of_two(16)
    assert is_power_of_two(2**30)
    assert not is_power_of_two(3)
    assert not is_power_of_two(0)
    assert not is_power_of_two(-16)
    print("All tests passed.")
