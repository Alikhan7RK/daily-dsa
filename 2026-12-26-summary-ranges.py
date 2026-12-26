"""LeetCode #228 — Summary Ranges (Easy)

Given a sorted list of distinct integers, describe it as ranges: "a->b" for a
run of consecutive numbers, "a" for a single number.

Idea (extend each run of consecutive numbers):
    Start a run at index i and move j forward while the next number is exactly
    one more than the current one. The run is nums[i]..nums[j]; write it out
    and start the next run at j + 1.

Complexity:
    Time  O(n) — each index is visited once.
    Space O(1) — apart from the returned list.
"""


def summary_ranges(nums: list[int]) -> list[str]:
    ranges = []
    i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        ranges.append(str(nums[i]) if i == j else f"{nums[i]}->{nums[j]}")
        i = j + 1
    return ranges


if __name__ == "__main__":
    assert summary_ranges([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
    assert summary_ranges([0, 2, 3, 4, 6, 8, 9]) == ["0", "2->4", "6", "8->9"]
    assert summary_ranges([]) == []
    assert summary_ranges([-3]) == ["-3"]
    assert summary_ranges([-2, -1, 0]) == ["-2->0"]  # negatives work too
    print("All tests passed.")
