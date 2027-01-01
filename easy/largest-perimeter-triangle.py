# Idea: sort descending; for the longest side c, the best partners are the two
# next largest. The first triple with b + c' > a wins; 0 if none works.
# Time: O(n log n), Space: O(n) for the sorted copy


def largest_perimeter(nums: list[int]) -> int:
    s = sorted(nums, reverse=True)
    for a, b, c in zip(s, s[1:], s[2:]):
        if b + c > a:
            return a + b + c
    return 0


if __name__ == "__main__":
    import random
    from itertools import combinations

    assert largest_perimeter([2, 1, 2]) == 5
    assert largest_perimeter([1, 2, 1, 10]) == 0
    assert largest_perimeter([3, 6, 2, 3]) == 8
    rng = random.Random(976)
    for _ in range(300):
        nums = [rng.randint(1, 12) for _ in range(rng.randint(3, 8))]
        best = max(
            (sum(t) for t in combinations(nums, 3) if 2 * max(t) < sum(t)), default=0
        )
        assert largest_perimeter(nums) == best, nums
    print("All tests passed.")
