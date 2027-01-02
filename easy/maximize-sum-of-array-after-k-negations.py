# Idea: flip negatives from the most negative up while k lasts. If flips remain
# and the count is odd, flip the smallest absolute value once more.
# Time: O(n log n), Space: O(n) for the sorted copy


def largest_sum_after_k_negations(nums: list[int], k: int) -> int:
    nums = sorted(nums)
    for i in range(len(nums)):
        if k and nums[i] < 0:
            nums[i] = -nums[i]
            k -= 1
    total = sum(nums)
    if k % 2:
        total -= 2 * min(abs(x) for x in nums)
    return total


def brute_force(nums, k):
    best = {tuple(nums)}
    for _ in range(k):
        best = {t[:i] + (-t[i],) + t[i + 1:] for t in best for i in range(len(t))}
    return max(sum(t) for t in best)


if __name__ == "__main__":
    import random

    assert largest_sum_after_k_negations([4, 2, 3], 1) == 5
    assert largest_sum_after_k_negations([3, -1, 0, 2], 3) == 6
    assert largest_sum_after_k_negations([2, -3, -1, 5, -4], 2) == 13
    rng = random.Random(1005)
    for _ in range(200):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 5))]
        k = rng.randint(1, 4)
        assert largest_sum_after_k_negations(nums, k) == brute_force(nums, k), (nums, k)
    print("All tests passed.")
