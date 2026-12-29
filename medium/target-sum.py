# Idea: plus-set P and minus-set N give P - N = target, P + N = total, so
# count subsets summing to (total + target) / 2 (0/1 knapsack, sums downward).
# Time: O(n * total), Space: O(total)


def find_target_sum_ways(nums: list[int], target: int) -> int:
    total = sum(nums)
    if abs(target) > total or (total + target) % 2:
        return 0
    goal = (total + target) // 2
    ways = [1] + [0] * goal
    for x in nums:
        for s in range(goal, x - 1, -1):
            ways[s] += ways[s - x]
    return ways[goal]


if __name__ == "__main__":
    import random
    from itertools import product

    assert find_target_sum_ways([1, 1, 1, 1, 1], 3) == 5
    assert find_target_sum_ways([1], 1) == 1
    assert find_target_sum_ways([0, 0, 1], 1) == 4  # each zero can take either sign
    assert find_target_sum_ways([1, 2], 4) == 0
    rng = random.Random(494)
    for _ in range(200):
        nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 8))]
        target = rng.randint(-8, 8)
        expected = sum(
            sum(s * x for s, x in zip(signs, nums)) == target
            for signs in product((1, -1), repeat=len(nums))
        )
        assert find_target_sum_ways(nums, target) == expected, (nums, target)
    print("All tests passed.")
