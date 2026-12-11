"""LeetCode #53 — Maximum Subarray (Medium)

Return the largest sum of any non-empty contiguous subarray.

Idea (Kadane's algorithm):
    For each position, find the best sum of a subarray ending exactly there.
    It either extends the best subarray ending at the previous position or
    starts fresh at the current number, whichever is larger. The answer is the
    largest of these sums.

Complexity:
    Time  O(n) — single pass.
    Space O(1) — two running values.
"""


def max_sub_array(nums: list[int]) -> int:
    best = ending_here = nums[0]
    for i in range(1, len(nums)):
        ending_here = max(nums[i], ending_here + nums[i])
        best = max(best, ending_here)
    return best


if __name__ == "__main__":
    assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
    assert max_sub_array([1]) == 1
    assert max_sub_array([5, 4, -1, 7, 8]) == 23  # the whole array
    assert max_sub_array([-3, -1, -2]) == -1  # all negative: the largest single number
    assert max_sub_array([3, -10, 4]) == 4  # starting fresh beats extending
    print("All tests passed.")
