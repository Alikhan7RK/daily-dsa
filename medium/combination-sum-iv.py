# Idea: order matters here, so ways[t] = sum of ways[t - x] over every number x
# (the last number of the sequence is x). Amounts go in the outer loop.
# Time: O(target * n), Space: O(target)


def combination_sum4(nums: list[int], target: int) -> int:
    ways = [1] + [0] * target
    for t in range(1, target + 1):
        ways[t] = sum(ways[t - x] for x in nums if x <= t)
    return ways[target]


def brute_force(nums, target):
    if target == 0:
        return 1
    return sum(brute_force(nums, target - x) for x in nums if x <= target)


if __name__ == "__main__":
    assert combination_sum4([1, 2, 3], 4) == 7
    assert combination_sum4([9], 3) == 0
    assert combination_sum4([2], 4) == 1
    for nums in ([1, 2, 3], [2, 5], [3, 4, 7]):
        for target in range(16):
            assert combination_sum4(nums, target) == brute_force(nums, target), (nums, target)
    print("All tests passed.")
