"""LeetCode #349 — Intersection of Two Arrays (Easy)

Return the distinct values that appear in both lists, in any order.

Idea (set intersection):
    Put the values of the first list in a set. Walk the second list and keep
    each value that is in that set, removing it once kept so the same value is
    not returned twice. (This is what set(a) & set(b) does internally.)

Complexity:
    Time  O(m + n) — one pass over each list.
    Space O(m) — the set of the first list's values.
"""


def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    remaining = set(nums1)
    result = []
    for x in nums2:
        if x in remaining:
            result.append(x)
            remaining.remove(x)
    return result


if __name__ == "__main__":
    assert intersection([1, 2, 2, 1], [2, 2]) == [2]
    assert sorted(intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert intersection([1, 2], [3, 4]) == []
    assert intersection([], [1]) == []
    print("All tests passed.")
