"""LeetCode #238 — Product of Array Except Self (Medium)

Return answer where answer[i] is the product of every element except nums[i],
in O(n) time and without using division.

Idea (prefix and suffix products):
    The product of everything except nums[i] equals (product of everything to
    its left) times (product of everything to its right). One left-to-right
    pass writes the left products into the answer; a right-to-left pass
    multiplies in a running right product.

Complexity:
    Time  O(n) — two passes.
    Space O(1) extra — only the output list plus one running variable.
"""


def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    answer = [1] * n
    left = 1
    for i in range(n):
        answer[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert product_except_self([2, 3]) == [3, 2]
    assert product_except_self([0, 0]) == [0, 0]
    assert product_except_self([5, -2, 1]) == [-2, 5, -10]
    print("All tests passed.")
