"""LeetCode #34 — Find First and Last Position of Element in Sorted Array (Medium)

In a sorted list, return [first index, last index] of target, or [-1, -1] if
it is not there, in O(log n) time.

Idea (two lower-bound searches):
    lower(x) returns the first index whose value is >= x. The first position
    of target is lower(target), if the value there really is target. The last
    position is just before the first value larger than target, which is
    lower(target + 1) - 1 for integers. The same helper does both searches.

Complexity:
    Time  O(log n) — two binary searches.
    Space O(1).
"""


def search_range(nums: list[int], target: int) -> list[int]:
    def lower(x):
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    start = lower(target)
    if start == len(nums) or nums[start] != target:
        return [-1, -1]
    return [start, lower(target + 1) - 1]


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert search_range([], 0) == [-1, -1]
    assert search_range([1], 1) == [0, 0]
    assert search_range([2, 2, 2], 2) == [0, 2]  # the whole list
    assert search_range([1, 2, 3], 4) == [-1, -1]  # past the end
    print("All tests passed.")
