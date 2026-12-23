"""LeetCode #448 — Find All Numbers Disappeared in an Array (Easy)

nums has n integers, each in [1, n]. Return all numbers in [1, n] that do not
appear in nums.

Idea (mark seen values with negative signs):
    Use the list itself as the "seen" table: for each value v, make
    nums[v - 1] negative. abs() recovers the original value of a slot that was
    already marked. Afterwards, slot i is still positive exactly when the
    value i + 1 never appeared.

Complexity:
    Time  O(n) — two passes.
    Space O(1) — no extra table; the input list is modified.
"""


def find_disappeared_numbers(nums: list[int]) -> list[int]:
    for x in nums:
        i = abs(x) - 1
        if nums[i] > 0:
            nums[i] = -nums[i]
    return [i + 1 for i, x in enumerate(nums) if x > 0]


if __name__ == "__main__":
    assert find_disappeared_numbers([4, 3, 2, 7, 8, 2, 3, 1]) == [5, 6]
    assert find_disappeared_numbers([1, 1]) == [2]
    assert find_disappeared_numbers([1]) == []  # nothing missing
    assert find_disappeared_numbers([2, 2]) == [1]
    assert find_disappeared_numbers([3, 3, 3]) == [1, 2]
    print("All tests passed.")
