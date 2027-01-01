# Idea: values are positive, so shrink the window while the product is >= k;
# each right edge adds right - left + 1 subarrays that end there.
# Time: O(n), Space: O(1)


def num_subarray_product_less_than_k(nums: list[int], k: int) -> int:
    if k <= 1:
        return 0
    product, left, count = 1, 0, 0
    for right, x in enumerate(nums):
        product *= x
        while product >= k:
            product //= nums[left]
            left += 1
        count += right - left + 1
    return count


if __name__ == "__main__":
    import random
    from math import prod

    assert num_subarray_product_less_than_k([10, 5, 2, 6], 100) == 8
    assert num_subarray_product_less_than_k([1, 2, 3], 0) == 0
    assert num_subarray_product_less_than_k([1, 1, 1], 1) == 0
    rng = random.Random(713)
    for _ in range(300):
        nums = [rng.randint(1, 6) for _ in range(rng.randint(1, 9))]
        k = rng.randint(0, 50)
        expected = sum(
            prod(nums[i:j]) < k for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)
        )
        assert num_subarray_product_less_than_k(nums, k) == expected, (nums, k)
    print("All tests passed.")
