"""LeetCode #268 — Missing Number (Easy)

nums holds n distinct numbers from the range [0, n], so exactly one number of
that range is missing. Return it.

Idea (Gauss sum):
    The numbers 0..n add up to n * (n + 1) / 2. Subtracting the sum of nums
    leaves exactly the missing number. Python integers do not overflow, so
    the sum is safe.

Complexity:
    Time  O(n) — one pass to sum the list.
    Space O(1).
"""


def missing_number(nums: list[int]) -> int:
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


if __name__ == "__main__":
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2  # the missing number is n itself
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert missing_number([0]) == 1
    assert missing_number([1]) == 0  # zero is missing
    print("All tests passed.")
