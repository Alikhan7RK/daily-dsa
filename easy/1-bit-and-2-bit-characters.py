# Idea: decode from the start: a 1 begins a two-bit character, a 0 is a one-bit
# character. The last 0 is one-bit exactly when decoding lands on it.
# Time: O(n), Space: O(1)


def is_one_bit_character(bits: list[int]) -> bool:
    i = 0
    while i < len(bits) - 1:
        i += bits[i] + 1
    return i == len(bits) - 1


if __name__ == "__main__":
    assert is_one_bit_character([1, 0, 0]) is True
    assert is_one_bit_character([1, 1, 1, 0]) is False
    assert is_one_bit_character([0]) is True
    assert is_one_bit_character([1, 1, 0]) is True
    print("All tests passed.")
