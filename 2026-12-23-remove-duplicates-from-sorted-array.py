"""LeetCode #26 — Remove Duplicates from Sorted Array (Easy)

Remove duplicates in place from a sorted list so each value appears once.
Return k, the number of unique values; the first k slots must hold them in
their original order.

Idea (write pointer):
    Because the list is sorted, equal values sit next to each other. Keep a
    write index k: nums[:k] is the deduplicated part. A value is new exactly
    when it differs from the last value written, nums[k - 1]; copy it to
    nums[k] and move k forward.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — the list is changed in place.
"""


def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0
    k = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:
            nums[k] = nums[i]
            k += 1
    return k


def check(nums, expected):
    k = remove_duplicates(nums)
    assert k == len(expected), (k, expected)
    assert nums[:k] == expected, (nums[:k], expected)


if __name__ == "__main__":
    check([1, 1, 2], [1, 2])
    check([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [0, 1, 2, 3, 4])
    check([1, 2, 3], [1, 2, 3])  # nothing to remove
    check([7, 7, 7], [7])
    check([], [])
    print("All tests passed.")
