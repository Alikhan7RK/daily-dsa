# Idea: every value but one appears three times, so for each of the 32 bit
# positions the number of set bits mod 3 is that bit of the single value.
# Time: O(32 * n), Space: O(1)


def single_number(nums: list[int]) -> int:
    result = 0
    for bit in range(32):
        if sum((x >> bit) & 1 for x in nums) % 3:
            result |= 1 << bit
    return result - (1 << 32) if result >= 1 << 31 else result  # back to signed


if __name__ == "__main__":
    import random

    assert single_number([2, 2, 3, 2]) == 3
    assert single_number([0, 1, 0, 1, 0, 1, 99]) == 99
    assert single_number([-2, -2, 1, 1, 4, 1, 4, 4, -4, -2]) == -4  # negatives
    rng = random.Random(137)
    for _ in range(200):
        values = rng.sample(range(-1000, 1000), rng.randint(1, 6))
        nums = values[:1] + [v for v in values[1:] for _ in range(3)]
        rng.shuffle(nums)
        assert single_number(nums) == values[0], nums
    print("All tests passed.")
