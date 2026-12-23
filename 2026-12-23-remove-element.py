"""LeetCode #27 — Remove Element (Easy)

Remove every occurrence of val from nums in place and return k, the number of
remaining elements. The first k slots must hold them (any order is allowed).

Idea (write pointer):
    Scan the list with one index and keep a second write index k. Every value
    that is not val is copied to nums[k], and k moves forward. When the scan
    ends, nums[:k] holds exactly the kept values.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — the list is changed in place.
"""


def remove_element(nums: list[int], val: int) -> int:
    k = 0
    for x in nums:
        if x != val:
            nums[k] = x
            k += 1
    return k


def check(nums, val, expected):
    k = remove_element(nums, val)
    assert k == len(expected), (k, expected)
    assert sorted(nums[:k]) == sorted(expected), (nums[:k], expected)


if __name__ == "__main__":
    check([3, 2, 2, 3], 3, [2, 2])
    check([0, 1, 2, 2, 3, 0, 4, 2], 2, [0, 1, 3, 0, 4])
    check([1], 1, [])  # everything removed
    check([4, 5], 3, [4, 5])  # val not present
    check([], 1, [])
    print("All tests passed.")
