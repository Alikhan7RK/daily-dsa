"""LeetCode #485 — Max Consecutive Ones (Easy)

Return the length of the longest run of 1s in a binary list.

Idea (running count):
    Keep the length of the current run of 1s: a 1 extends it and a 0 resets
    it to zero. The answer is the largest value the run reaches.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""


def find_max_consecutive_ones(nums: list[int]) -> int:
    best = run = 0
    for x in nums:
        run = run + 1 if x == 1 else 0
        best = max(best, run)
    return best


if __name__ == "__main__":
    assert find_max_consecutive_ones([1, 1, 0, 1, 1, 1]) == 3
    assert find_max_consecutive_ones([1, 0, 1, 1, 0, 1]) == 2
    assert find_max_consecutive_ones([0]) == 0
    assert find_max_consecutive_ones([1]) == 1
    assert find_max_consecutive_ones([]) == 0
    print("All tests passed.")
