# Idea: count every sum a + b from the first two lists; then for every c + d
# from the other two, the matching pairs are the count of -(c + d).
# Time: O(n^2), Space: O(n^2)

from collections import Counter


def four_sum_count(nums1, nums2, nums3, nums4) -> int:
    pair_sums = Counter(a + b for a in nums1 for b in nums2)
    return sum(pair_sums[-(c + d)] for c in nums3 for d in nums4)


if __name__ == "__main__":
    import random
    from itertools import product

    assert four_sum_count([1, 2], [-2, -1], [-1, 2], [0, 2]) == 2
    assert four_sum_count([0], [0], [0], [0]) == 1
    rng = random.Random(454)
    for _ in range(100):
        n = rng.randint(1, 5)
        lists = [[rng.randint(-3, 3) for _ in range(n)] for _ in range(4)]
        expected = sum(sum(t) == 0 for t in product(*lists))
        assert four_sum_count(*lists) == expected, lists
    print("All tests passed.")
