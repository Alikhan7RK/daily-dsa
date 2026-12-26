"""LeetCode #1480 — Running Sum of 1d Array (Easy)

Return a list where element i is the sum of nums[0..i].

Idea (prefix sums):
    Each running sum is the previous running sum plus the current value, so
    one pass with a running total builds the whole list. This list of prefix
    sums is the basis of many range-sum tricks.

Complexity:
    Time  O(n).
    Space O(1) — apart from the returned list.
"""

from itertools import accumulate


def running_sum(nums: list[int]) -> list[int]:
    result = []
    total = 0
    for x in nums:
        total += x
        result.append(total)
    return result


if __name__ == "__main__":
    assert running_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_sum([1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5]
    assert running_sum([3, 1, 2, 10, 1]) == [3, 4, 6, 16, 17]
    assert running_sum([]) == []
    assert running_sum([5, -5, 2]) == list(accumulate([5, -5, 2]))
    print("All tests passed.")
