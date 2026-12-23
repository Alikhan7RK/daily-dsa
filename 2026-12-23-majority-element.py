"""LeetCode #169 — Majority Element (Easy)

Return the element that appears more than n / 2 times. It always exists.

Idea (Boyer-Moore voting):
    Keep a candidate and a counter. A matching value adds a vote, any other
    value removes one, and when the counter is 0 the next value becomes the
    new candidate. Each removed vote cancels one majority value against one
    other value. The majority has more copies than all other values together,
    so it is the candidate left at the end.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — just the candidate and the counter.
"""


def majority_element(nums: list[int]) -> int:
    candidate, count = None, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate


if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    assert majority_element([1]) == 1
    assert majority_element([6, 5, 5]) == 5  # candidate changes on the way
    assert majority_element([-1, -1, 2]) == -1
    print("All tests passed.")
