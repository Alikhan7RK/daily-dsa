"""LeetCode #287 — Find the Duplicate Number (Medium)

nums has n + 1 integers, each in [1, n], so at least one value repeats; only
one value does, possibly many times. Find it without changing nums and with
O(1) extra space.

Idea (Floyd cycle detection):
    Read the list as a linked list where index i points to index nums[i].
    Every value is in [1, n], so the walk from index 0 never leaves the list,
    and the repeated value is an index that two different indices point to:
    the start of a cycle. Find a meeting point with slow and fast pointers.
    Then restart one pointer and move both one step at a time; they meet at
    the cycle's entrance, which is the duplicate.

Complexity:
    Time  O(n) — both phases take a linear number of steps.
    Space O(1) — two pointers; nums is not changed.
"""

import random


def find_duplicate(nums: list[int]) -> int:
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


if __name__ == "__main__":
    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    assert find_duplicate([3, 3, 3, 3, 3]) == 3  # repeated many times
    assert find_duplicate([1, 1]) == 1
    assert find_duplicate([2, 2, 2]) == 2
    rng = random.Random(287)
    for _ in range(300):
        n = rng.randint(1, 10)
        dup = rng.randint(1, n)
        nums = list(range(1, n + 1)) + [dup]
        # Overwrite a few random slots with dup so it can appear many times.
        for _ in range(rng.randint(0, n - 1)):
            nums[rng.randrange(n + 1)] = dup
        rng.shuffle(nums)
        assert find_duplicate(nums) == dup, nums
    print("All tests passed.")
