"""LeetCode #167 — Two Sum II - Input Array Is Sorted (Medium)

Given a 1-indexed list sorted in non-decreasing order, return the 1-based
indices of the two numbers that add up to target, using O(1) extra space.

Idea (two pointers):
    Start with one pointer at each end. If their sum is too small, the left
    number must grow, so move left right; if too big, move right left. The
    sorted order guarantees we never skip past the answer.

Complexity:
    Time  O(n) — the pointers move toward each other at most n times.
    Space O(1).
"""


def two_sum(numbers: list[int], target: int) -> list[int]:
    i, j = 0, len(numbers) - 1
    while i < j:
        total = numbers[i] + numbers[j]
        if total == target:
            return [i + 1, j + 1]
        if total < target:
            i += 1
        else:
            j -= 1
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum([2, 3, 4], 6) == [1, 3]
    assert two_sum([-1, 0], -1) == [1, 2]
    assert two_sum([1, 2, 3, 4, 4, 9], 8) == [4, 5]
    assert two_sum([0, 0, 3, 4], 0) == [1, 2]
    print("All tests passed.")
