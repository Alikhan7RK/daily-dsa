"""LeetCode #88 — Merge Sorted Array (Easy)

nums1 has m sorted values followed by n empty slots; nums2 has n sorted
values. Merge nums2 into nums1 in place so nums1 ends up sorted.

Idea (fill from the back):
    Filling from the front would overwrite values of nums1 that are not merged
    yet. The free space is at the back, so fill from the back instead: compare
    the largest unmerged values of each list and put the bigger one in the
    last free slot. Once nums2 is used up, the rest of nums1 is already in
    place.

Complexity:
    Time  O(m + n) — each slot is filled once.
    Space O(1) — nums1 is changed in place.
"""


def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1


def check(nums1, m, nums2, n, expected):
    merge(nums1, m, nums2, n)
    assert nums1 == expected, (nums1, expected)


if __name__ == "__main__":
    check([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3, [1, 2, 2, 3, 5, 6])
    check([1], 1, [], 0, [1])  # nothing to merge
    check([0], 0, [1], 1, [1])  # nums1 starts empty
    check([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3, [1, 2, 3, 4, 5, 6])
    check([1, 2, 3, 0, 0, 0], 3, [4, 5, 6], 3, [1, 2, 3, 4, 5, 6])
    print("All tests passed.")
