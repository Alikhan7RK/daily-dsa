"""LeetCode #15 — 3Sum (Medium)

Return every unique triplet [a, b, c] from nums with a + b + c == 0.

Idea (sort + two pointers):
    Sort the list. Fix each value as the first element, then find pairs that
    sum to its negative with two pointers on the rest, as in Two Sum II.
    Skipping values equal to the previous one (for the fixed element and
    after each match) keeps the triplets unique without a set.

Complexity:
    Time  O(n^2) — an O(n) two-pointer scan for each of n fixed values.
    Space O(1) extra besides the output (sorting is in place).
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    result = []
    for i in range(len(nums) - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                result.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
    return result


if __name__ == "__main__":
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 1, 1]) == []
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([-2, 0, 1, 1, 2]) == [[-2, 0, 2], [-2, 1, 1]]
    print("All tests passed.")
