"""LeetCode #217 — Contains Duplicate (Easy)

Return True if any value appears at least twice in the list, else False.

Idea (hash set):
    Walk the list and remember every value in a set. If a value is already in
    the set, we've seen it before, so there is a duplicate. Set lookups are
    O(1) on average, which beats comparing every pair.

Complexity:
    Time  O(n) — one pass with O(1) average set operations.
    Space O(n) — the set may hold every value.
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1])
    assert not contains_duplicate([1, 2, 3, 4])
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2])
    assert not contains_duplicate([])
    assert not contains_duplicate([7])
    print("All tests passed.")
