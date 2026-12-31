# Idea: a harmonious subsequence uses only values x and x + 1 (both present),
# so count every value and take the best count[x] + count[x + 1].
# Time: O(n), Space: O(n)

from collections import Counter


def find_lhs(nums: list[int]) -> int:
    counts = Counter(nums)
    return max((counts[x] + counts[x + 1] for x in counts if x + 1 in counts), default=0)


if __name__ == "__main__":
    assert find_lhs([1, 3, 2, 2, 5, 2, 3, 7]) == 5  # 3 2 2 2 3
    assert find_lhs([1, 2, 3, 4]) == 2
    assert find_lhs([1, 1, 1, 1]) == 0  # needs two different values
    assert find_lhs([-1, 0, 0, 5]) == 3
    print("All tests passed.")
