"""LeetCode #219 — Contains Duplicate II (Easy)

Return True if two different indices i and j have nums[i] == nums[j] and
abs(i - j) <= k.

Idea (last index of each value):
    For each value, only its most recent index matters: an older copy is
    further away, so it can never be the closer partner. Keep a dict from
    value to its last index. If the current value was seen at most k positions
    ago, the answer is True.

Complexity:
    Time  O(n) — one pass with O(1) dict operations.
    Space O(n) — the dict may hold every distinct value.
"""


def contains_nearby_duplicate(nums: list[int], k: int) -> bool:
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i
    return False


if __name__ == "__main__":
    assert contains_nearby_duplicate([1, 2, 3, 1], 3) is True
    assert contains_nearby_duplicate([1, 0, 1, 1], 1) is True
    assert contains_nearby_duplicate([1, 2, 3, 1, 2, 3], 2) is False  # too far apart
    assert contains_nearby_duplicate([1, 2, 1], 2) is True
    assert contains_nearby_duplicate([99, 99], 0) is False  # k = 0 allows no pair
    assert contains_nearby_duplicate([1], 5) is False
    print("All tests passed.")
