# Idea: after sorting, the best product is either the three largest values or
# the two most negative values times the largest one.
# Time: O(n log n), Space: O(n) for the sorted copy


def maximum_product(nums: list[int]) -> int:
    s = sorted(nums)
    return max(s[-1] * s[-2] * s[-3], s[0] * s[1] * s[-1])


if __name__ == "__main__":
    import random
    from itertools import combinations

    assert maximum_product([1, 2, 3]) == 6
    assert maximum_product([1, 2, 3, 4]) == 24
    assert maximum_product([-100, -98, -1, 2, 3, 4]) == 39200  # two negatives
    assert maximum_product([-1, -2, -3]) == -6
    rng = random.Random(628)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(3, 8))]
        assert maximum_product(nums) == max(a * b * c for a, b, c in combinations(nums, 3))
    print("All tests passed.")
