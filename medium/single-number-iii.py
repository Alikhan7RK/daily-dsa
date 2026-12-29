# Idea: XOR of all is a ^ b; its lowest set bit is where a and b differ, so
# XOR each of the two groups split by that bit to get a and b.
# Time: O(n), Space: O(1)


def single_number(nums: list[int]) -> list[int]:
    both = 0
    for x in nums:
        both ^= x
    bit = both & -both
    a = 0
    for x in nums:
        if x & bit:
            a ^= x
    return [a, both ^ a]


if __name__ == "__main__":
    import random

    assert sorted(single_number([1, 2, 1, 3, 2, 5])) == [3, 5]
    assert sorted(single_number([-1, 0])) == [-1, 0]
    assert sorted(single_number([0, 1])) == [0, 1]
    rng = random.Random(260)
    for _ in range(300):
        values = rng.sample(range(-500, 500), rng.randint(2, 7))
        nums = values[:2] + [v for v in values[2:] for _ in range(2)]
        rng.shuffle(nums)
        assert sorted(single_number(nums)) == sorted(values[:2]), nums
    print("All tests passed.")
