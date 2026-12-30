# Idea: if nums[i] continues the same step as the two before it, every slice
# ending at i - 1 extends to i, plus one new slice of length 3: run += 1.
# Time: O(n), Space: O(1)


def number_of_arithmetic_slices(nums: list[int]) -> int:
    total = run = 0
    for i in range(2, len(nums)):
        if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
            run += 1
            total += run
        else:
            run = 0
    return total


def brute_force(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 2, len(nums)):
            part = nums[i:j + 1]
            if len({b - a for a, b in zip(part, part[1:])}) == 1:
                count += 1
    return count


if __name__ == "__main__":
    import random

    assert number_of_arithmetic_slices([1, 2, 3, 4]) == 3
    assert number_of_arithmetic_slices([1]) == 0
    assert number_of_arithmetic_slices([7, 7, 7, 7]) == 3
    rng = random.Random(413)
    for _ in range(300):
        nums = [rng.randint(0, 3) for _ in range(rng.randint(1, 10))]
        assert number_of_arithmetic_slices(nums) == brute_force(nums), nums
    print("All tests passed.")
