"""LeetCode #45 — Jump Game II (Medium)

nums[i] is the longest jump allowed from index i. Return the fewest jumps
needed to reach the last index (it is always reachable).

Idea (greedy by reach windows):
    Think of it as BFS without a queue. All indices reachable with j jumps
    form a window ending at current_end. While scanning that window, track
    the farthest index any of them can reach: that is where the window for
    j + 1 jumps ends. Each time the scan reaches current_end, one more jump is
    needed. The scan stops before the last index, because nothing has to be
    jumped from there.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""

import random


def jump(nums: list[int]) -> int:
    jumps = 0
    current_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps


def brute_force(nums):
    best = [0] + [float("inf")] * (len(nums) - 1)
    for i in range(len(nums)):
        for j in range(i + 1, min(len(nums), i + nums[i] + 1)):
            best[j] = min(best[j], best[i] + 1)
    return best[-1]


if __name__ == "__main__":
    assert jump([2, 3, 1, 1, 4]) == 2
    assert jump([2, 3, 0, 1, 4]) == 2
    assert jump([0]) == 0  # already at the last index
    assert jump([1, 1, 1, 1]) == 3
    assert jump([10, 1]) == 1
    rng = random.Random(45)
    for _ in range(300):
        nums = [rng.randint(1, 4) for _ in range(rng.randint(1, 12))]
        assert jump(nums) == brute_force(nums), nums
    print("All tests passed.")
