# Idea: up = longest wiggle ending with a rise, down = ending with a fall.
# A rise extends a sequence that ended with a fall, and the other way round.
# Time: O(n), Space: O(1)


def wiggle_max_length(nums: list[int]) -> int:
    up = down = 1
    for a, b in zip(nums, nums[1:]):
        if b > a:
            up = down + 1
        elif b < a:
            down = up + 1
    return max(up, down)


def brute_force(nums):
    from itertools import combinations

    for size in range(len(nums), 0, -1):
        for idx in combinations(range(len(nums)), size):
            diffs = [nums[j] - nums[i] for i, j in zip(idx, idx[1:])]
            if all(d != 0 for d in diffs) and all(x * y < 0 for x, y in zip(diffs, diffs[1:])):
                return size
    return 0


if __name__ == "__main__":
    import random

    assert wiggle_max_length([1, 7, 4, 9, 2, 5]) == 6
    assert wiggle_max_length([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]) == 7
    assert wiggle_max_length([1, 2, 3, 4, 5, 6, 7, 8, 9]) == 2
    assert wiggle_max_length([5, 5]) == 1
    rng = random.Random(376)
    for _ in range(300):
        nums = [rng.randint(0, 4) for _ in range(rng.randint(1, 9))]
        assert wiggle_max_length(nums) == brute_force(nums), nums
    print("All tests passed.")
