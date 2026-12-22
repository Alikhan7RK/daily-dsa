"""LeetCode #55 — Jump Game (Medium)

nums[i] is the maximum jump length from index i. Starting at index 0, return
True if the last index can be reached.

Idea (greedy farthest reach):
    Scan from left to right and keep the farthest index reachable so far. From
    index i it can grow to i + nums[i]. If the scan ever gets to an index
    beyond that reach, nothing can jump over the gap and the answer is False.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — a single number.
"""


def can_jump(nums: list[int]) -> bool:
    reach = 0
    for i, jump in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + jump)
    return True


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False  # every path stops at the 0
    assert can_jump([0]) is True  # already at the last index
    assert can_jump([0, 1]) is False
    assert can_jump([2, 0, 0]) is True  # jumps over a zero
    print("All tests passed.")
