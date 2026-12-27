# Idea: count the values of one list, then walk the other and take a value
# whenever its remaining count is above zero, using up one copy each time.
# Time: O(n + m), Space: O(n) for the counts of the first list

from collections import Counter


def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    remaining = Counter(nums1)
    result = []
    for x in nums2:
        if remaining[x] > 0:
            result.append(x)
            remaining[x] -= 1
    return result


if __name__ == "__main__":
    # The answer may be in any order, so compare sorted lists.
    assert sorted(intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
    assert sorted(intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert intersect([1, 2], [3, 4]) == []
    assert intersect([2], [2, 2, 2]) == [2]  # only one copy to share
    print("All tests passed.")
