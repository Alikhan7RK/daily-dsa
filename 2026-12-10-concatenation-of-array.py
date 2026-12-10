"""LeetCode #1929 — Concatenation of Array (Easy)

Given nums of length n, return ans of length 2n where ans[i] = nums[i] and
ans[i + n] = nums[i] — that is, nums followed by itself.

Idea (array construction):
    Allocate a result of size 2n and write each element into both of its
    positions, i and i + n, in a single pass. (In Python, nums + nums does
    the same thing; the loop shows what happens underneath.)

Complexity:
    Time  O(n) — one pass.
    Space O(n) — the 2n-length output.
"""


def get_concatenation(nums: list[int]) -> list[int]:
    n = len(nums)
    ans = [0] * (2 * n)
    for i, x in enumerate(nums):
        ans[i] = x
        ans[i + n] = x
    return ans


if __name__ == "__main__":
    assert get_concatenation([1, 2, 1]) == [1, 2, 1, 1, 2, 1]
    assert get_concatenation([1, 3, 2, 1]) == [1, 3, 2, 1, 1, 3, 2, 1]
    assert get_concatenation([]) == []
    assert get_concatenation([7]) == [7, 7]
    print("All tests passed.")
