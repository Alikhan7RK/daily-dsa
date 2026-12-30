# Idea: keep a write index for the next even slot; each even number found is
# swapped there, so all evens end up before all odds, in place.
# Time: O(n), Space: O(1)


def sort_array_by_parity(nums: list[int]) -> list[int]:
    nums = nums[:]
    k = 0
    for i, x in enumerate(nums):
        if x % 2 == 0:
            nums[k], nums[i] = nums[i], nums[k]
            k += 1
    return nums


if __name__ == "__main__":
    import random

    assert sort_array_by_parity([3, 1, 2, 4]) == [2, 4, 3, 1]
    assert sort_array_by_parity([0]) == [0]
    rng = random.Random(905)
    for _ in range(300):
        nums = [rng.randint(0, 9) for _ in range(rng.randint(0, 10))]
        out = sort_array_by_parity(nums)
        evens = sum(x % 2 == 0 for x in nums)
        assert sorted(out) == sorted(nums)
        assert all(x % 2 == 0 for x in out[:evens]) and all(x % 2 for x in out[evens:])
    print("All tests passed.")
