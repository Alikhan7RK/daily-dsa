# Idea: pairs start at even indices before the single element and at odd ones
# after it; check the pair at an even mid and keep the half that holds it.
# Time: O(log n), Space: O(1)


def single_non_duplicate(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid % 2:
            mid -= 1
        if nums[mid] == nums[mid + 1]:
            lo = mid + 2
        else:
            hi = mid
    return nums[lo]


if __name__ == "__main__":
    assert single_non_duplicate([1, 1, 2, 3, 3, 4, 4, 8, 8]) == 2
    assert single_non_duplicate([3, 3, 7, 7, 10, 11, 11]) == 10
    assert single_non_duplicate([5]) == 5
    for n_pairs in range(0, 8):
        for pos in range(n_pairs + 1):
            values = list(range(0, 2 * (n_pairs + 1), 2))
            single = values[pos]
            nums = sorted([v for v in values if v != single] * 2 + [single])
            assert single_non_duplicate(nums) == single, nums
    print("All tests passed.")
