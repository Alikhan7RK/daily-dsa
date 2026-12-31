# Idea: a subarray's sum is a multiple of k when the prefix sums at its two
# ends leave the same remainder mod k; it must also have length at least 2.
# Time: O(n), Space: O(min(n, k))


def check_subarray_sum(nums: list[int], k: int) -> bool:
    first = {0: -1}
    total = 0
    for i, x in enumerate(nums):
        total = (total + x) % k
        if total in first:
            if i - first[total] >= 2:
                return True
        else:
            first[total] = i
    return False


if __name__ == "__main__":
    import random

    assert check_subarray_sum([23, 2, 4, 6, 7], 6) is True
    assert check_subarray_sum([23, 2, 6, 4, 7], 6) is True
    assert check_subarray_sum([23, 2, 6, 4, 7], 13) is False
    assert check_subarray_sum([0], 1) is False  # length 1 does not count
    assert check_subarray_sum([5, 0, 0, 0], 3) is True  # 0 + 0
    rng = random.Random(523)
    for _ in range(500):
        nums = [rng.randint(0, 9) for _ in range(rng.randint(1, 8))]
        k = rng.randint(1, 10)
        expected = any(
            sum(nums[i:j]) % k == 0 for i in range(len(nums)) for j in range(i + 2, len(nums) + 1)
        )
        assert check_subarray_sum(nums, k) == expected, (nums, k)
    print("All tests passed.")
