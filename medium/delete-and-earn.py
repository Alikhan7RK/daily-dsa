# Idea: taking value v earns v times its count and removes v - 1 and v + 1, so
# this is House Robber over the values 0..max, where neighbours cannot both go.
# Time: O(n + V) for V the largest value, Space: O(V)


def delete_and_earn(nums: list[int]) -> int:
    points = [0] * (max(nums) + 1)
    for x in nums:
        points[x] += x
    take, skip = 0, 0
    for p in points:
        take, skip = skip + p, max(take, skip)
    return max(take, skip)


def brute_force(nums):
    if not nums:
        return 0
    return max(
        x + brute_force([y for i, y in enumerate(nums) if i != k and y not in (x - 1, x + 1)])
        for k, x in enumerate(nums)
    )


if __name__ == "__main__":
    import random

    assert delete_and_earn([3, 4, 2]) == 6
    assert delete_and_earn([2, 2, 3, 3, 3, 4]) == 9
    assert delete_and_earn([1]) == 1
    rng = random.Random(740)
    for _ in range(100):
        nums = [rng.randint(1, 5) for _ in range(rng.randint(1, 6))]
        assert delete_and_earn(nums) == brute_force(nums), nums
    print("All tests passed.")
