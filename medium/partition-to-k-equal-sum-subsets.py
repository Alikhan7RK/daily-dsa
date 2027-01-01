# Idea: each bucket must reach total / k. Place numbers largest first into
# buckets, undoing on failure; skip buckets with the same current sum.
# Time: O(k^n) worst case (pruning makes it fast in practice), Space: O(n)


def can_partition_k_subsets(nums: list[int], k: int) -> bool:
    total = sum(nums)
    if total % k:
        return False
    target = total // k
    nums = sorted(nums, reverse=True)
    if nums[0] > target:
        return False
    buckets = [0] * k

    def place(i):
        if i == len(nums):
            return True
        tried = set()
        for b in range(k):
            if buckets[b] + nums[i] <= target and buckets[b] not in tried:
                tried.add(buckets[b])
                buckets[b] += nums[i]
                if place(i + 1):
                    return True
                buckets[b] -= nums[i]
        return False

    return place(0)


def brute_force(nums, k):
    from itertools import product

    total = sum(nums)
    if total % k:
        return False
    for labels in product(range(k), repeat=len(nums)):
        sums = [0] * k
        for x, g in zip(nums, labels):
            sums[g] += x
        if len(set(sums)) == 1:
            return True
    return False


if __name__ == "__main__":
    import random

    assert can_partition_k_subsets([4, 3, 2, 3, 5, 2, 1], 4) is True
    assert can_partition_k_subsets([1, 2, 3, 4], 3) is False
    assert can_partition_k_subsets([2, 2, 2, 2, 3, 4, 5], 4) is False
    rng = random.Random(698)
    for _ in range(150):
        nums = [rng.randint(1, 6) for _ in range(rng.randint(1, 7))]
        k = rng.randint(1, 3)
        assert can_partition_k_subsets(nums, k) == brute_force(nums, k), (nums, k)
    print("All tests passed.")
