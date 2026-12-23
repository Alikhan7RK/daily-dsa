"""LeetCode #75 — Sort Colors (Medium)

Sort a list containing only 0s, 1s and 2s in place, in one pass, without a
library sort.

Idea (Dutch national flag):
    Keep three regions: nums[:low] are 0s, nums[low:mid] are 1s and
    nums[high + 1:] are 2s; nums[mid:high + 1] is still unsorted. Look at
    nums[mid]: a 0 is swapped to the low region, a 1 already fits, and a 2 is
    swapped to the high region. After swapping in a 2, mid stays where it is,
    because the value swapped back from the end has not been checked yet.

Complexity:
    Time  O(n) — each step shrinks the unsorted part by one.
    Space O(1) — the list is sorted in place.
"""

import random


def sort_colors(nums: list[int]) -> None:
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1


def sorted_copy(nums):
    nums = nums[:]
    sort_colors(nums)
    return nums


if __name__ == "__main__":
    assert sorted_copy([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
    assert sorted_copy([2, 0, 1]) == [0, 1, 2]
    assert sorted_copy([0]) == [0]
    assert sorted_copy([]) == []
    assert sorted_copy([2, 2, 2]) == [2, 2, 2]
    rng = random.Random(75)
    for _ in range(200):
        nums = [rng.randint(0, 2) for _ in range(rng.randint(0, 12))]
        assert sorted_copy(nums) == sorted(nums), nums
    print("All tests passed.")
